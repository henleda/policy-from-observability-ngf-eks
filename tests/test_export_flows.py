#!/usr/bin/env python3
"""Tests for export_flows.py"""
import json
import sys
from pathlib import Path

# Add scripts to path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from export_flows import parse_hubble_flow, collect_from_file


def test_parse_hubble_flow_tcp():
    """Test parsing a TCP flow."""
    raw = {
        "flow": {
            "time": "2024-01-15T10:30:00.123456Z",
            "verdict": "FORWARDED",
            "source": {
                "identity": 12345,
                "namespace": "default",
                "pod_name": "frontend-abc",
                "labels": ["app=frontend"],
            },
            "destination": {
                "identity": 67890,
                "namespace": "backend",
                "pod_name": "api-server-xyz",
                "labels": ["app=api-server"],
            },
            "l4": {"TCP": {"source_port": 45678, "destination_port": 8080}},
            "traffic_direction": "EGRESS",
        }
    }

    result = parse_hubble_flow(raw)

    assert result is not None
    assert result["time"] == "2024-01-15T10:30:00.123456Z"
    assert result["verdict"] == "FORWARDED"
    assert result["src_namespace"] == "default"
    assert result["dst_namespace"] == "backend"
    assert result["dst_port"] == 8080
    assert result["protocol"] == "TCP"


def test_parse_hubble_flow_udp():
    """Test parsing a UDP flow (e.g., DNS)."""
    raw = {
        "flow": {
            "time": "2024-01-15T10:30:00Z",
            "verdict": "FORWARDED",
            "source": {"identity": 1, "namespace": "default"},
            "destination": {"identity": 2, "namespace": "kube-system"},
            "l4": {"UDP": {"source_port": 12345, "destination_port": 53}},
        }
    }

    result = parse_hubble_flow(raw)

    assert result is not None
    assert result["protocol"] == "UDP"
    assert result["dst_port"] == 53


def test_parse_hubble_flow_missing_flow_key():
    """Test that missing flow key returns None."""
    raw = {"not_a_flow": {}}
    result = parse_hubble_flow(raw)
    assert result is None


def test_parse_hubble_flow_empty_dict():
    """Test that empty dict returns None."""
    result = parse_hubble_flow({})
    assert result is None


def test_collect_from_file():
    """Test reading flows from testdata file."""
    testdata_path = Path(__file__).parent.parent / "testdata" / "hubble_sample.jsonl"
    flows = collect_from_file(str(testdata_path))

    assert len(flows) == 4

    # Check first flow (frontend -> api-server)
    assert flows[0]["src_namespace"] == "default"
    assert flows[0]["dst_namespace"] == "backend"
    assert flows[0]["dst_port"] == 8080
    assert flows[0]["verdict"] == "FORWARDED"

    # Check dropped flow
    dropped = [f for f in flows if f["verdict"] == "DROPPED"]
    assert len(dropped) == 1
    assert dropped[0]["dst_port"] == 22  # SSH attempt

    # Check DNS flow (UDP)
    dns = [f for f in flows if f["dst_port"] == 53]
    assert len(dns) == 1
    assert dns[0]["protocol"] == "UDP"


if __name__ == "__main__":
    test_parse_hubble_flow_tcp()
    test_parse_hubble_flow_udp()
    test_parse_hubble_flow_missing_flow_key()
    test_parse_hubble_flow_empty_dict()
    test_collect_from_file()
    print("All tests passed!")
