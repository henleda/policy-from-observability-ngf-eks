# EKS Setup (Cilium + Hubble + Tetragon + NGF)

This guide sets up an EKS cluster ready for:
- Cilium (CNI) + Hubble
- Tetragon runtime telemetry
- NGINX Gateway Fabric (Gateway API) as north-south entry
- OpenTelemetry Collector to capture route intent

## 0) Prereqs
- aws cli configured
- kubectl
- helm
- eksctl
- (optional) cilium cli, hubble cli

## 1) Create an EKS cluster (example)
Pick a region and name; keep it small for prototyping.

Example eksctl command (edit as needed):
- 2 nodes (t3.large)
- managed nodegroup
- Kubernetes 1.29+ recommended

## 2) Install Cilium with Helm
Use Helm-based install. For EKS you must ensure the cluster’s CNI is replaced by Cilium per your preferred method.
(For MVP: pick a known-good Cilium-on-EKS recipe used by your org.)

Set:
- hubble enabled
- hubble relay enabled
- hubble ui enabled
- policy audit mode enabled (do not enforce yet)

Reference: Cilium docs show enabling audit mode via Helm values/upgrade. 
https://docs.cilium.io/en/stable/security/policy-creation.html

## 3) Enable Policy Audit Mode
Audit mode ensures policies are evaluated but not enforced.
In Hubble, verdicts appear as AUDIT rather than DROP/FORWARDED.

## 4) Install Tetragon
Install using Helm and set:
- tetragon.enablePolicyFilter=true (required for k8s namespace/pod label filtering)
- keep it in observe mode initially

Reference: Tetragon Helm chart and docs.
https://tetragon.io/docs/reference/helm-chart/

## 5) Verify
- `kubectl get pods -n kube-system` includes cilium + hubble relay + ui
- `hubble status`
- `kubectl get pods -n kube-system | grep tetragon`

## 6) Next
Proceed to `docs/NGF_SETUP.md` to install NGINX Gateway Fabric and deploy a sample Gateway/HTTPRoute.

