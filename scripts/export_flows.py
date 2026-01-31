#!/usr/bin/env python3
"""
Export Hubble flows to JSON.

Collects network flow data from Hubble (Cilium's observability layer) and
outputs normalized JSON for downstream processing.

Usage:
    # Live collection from Hubble relay (requires running cluster)
    python export_flows.py --out out/flows.json --since 5m

    # From a file (for testing or replay)
    python export_flows.py --out out/flows.json --input testdata/hubble_sample.jsonl
"""
import argparse
import json
import subprocess
import sys
from typing import Any


def parse_hubble_flow(raw: dict[str, Any]) -> dict[str, Any] | None:
    """
    Normalize a raw Hubble flow into a canonical record.

    Returns None if the flow cannot be parsed (e.g., missing required fields).
    """
    flow = raw.get("flow")
    if not flow:
        return None

    src = flow.get("source", {})
    dst = flow.get("destination", {})
    l4 = flow.get("l4", {})

    # Extract L4 info (TCP or UDP)
    src_port = None
    dst_port = None
    protocol = None
    if "TCP" in l4:
        protocol = "TCP"
        src_port = l4["TCP"].get("source_port")
        dst_port = l4["TCP"].get("destination_port")
    elif "UDP" in l4:
        protocol = "UDP"
        src_port = l4["UDP"].get("source_port")
        dst_port = l4["UDP"].get("destination_port")
    elif "ICMP" in l4:
        protocol = "ICMP"

    return {
        "time": flow.get("time"),
        "verdict": flow.get("verdict"),
        "src_identity": src.get("identity"),
        "src_namespace": src.get("namespace"),
        "src_pod": src.get("pod_name"),
        "src_labels": src.get("labels", []),
        "dst_identity": dst.get("identity"),
        "dst_namespace": dst.get("namespace"),
        "dst_pod": dst.get("pod_name"),
        "dst_labels": dst.get("labels", []),
        "protocol": protocol,
        "src_port": src_port,
        "dst_port": dst_port,
        "traffic_direction": flow.get("traffic_direction"),
    }


def collect_from_hubble(since: str) -> list[dict[str, Any]]:
    """Collect flows from Hubble CLI."""
    cmd = ["hubble", "observe", "-o", "json", "--since", since]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    except FileNotFoundError:
        print("Error: hubble CLI not found. Install it or use --input for file mode.", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error running hubble: {e.stderr}", file=sys.stderr)
        sys.exit(1)

    flows = []
    for line in result.stdout.strip().split("\n"):
        if not line:
            continue
        try:
            raw = json.loads(line)
            parsed = parse_hubble_flow(raw)
            if parsed:
                flows.append(parsed)
        except json.JSONDecodeError:
            continue
    return flows


def collect_from_file(path: str) -> list[dict[str, Any]]:
    """Collect flows from a JSONL file."""
    flows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                raw = json.loads(line)
                parsed = parse_hubble_flow(raw)
                if parsed:
                    flows.append(parsed)
            except json.JSONDecodeError:
                continue
    return flows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export Hubble flows to JSON",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Live collection (last 5 minutes)
  %(prog)s --out out/flows.json --since 5m

  # From file (for testing)
  %(prog)s --out out/flows.json --input testdata/hubble_sample.jsonl
        """,
    )
    parser.add_argument("--out", required=True, help="Output JSON file path")
    parser.add_argument("--input", help="Input JSONL file (instead of live Hubble)")
    parser.add_argument("--since", default="5m", help="Time window for live collection (default: 5m)")
    args = parser.parse_args()

    if args.input:
        flows = collect_from_file(args.input)
    else:
        flows = collect_from_hubble(args.since)

    with open(args.out, "w") as f:
        json.dump(flows, f, indent=2)

    print(f"Exported {len(flows)} flows to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
