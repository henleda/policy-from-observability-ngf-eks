# NGINX Gateway Fabric Setup (Gateway API on EKS)

Goal:
- Use **NGINX Gateway Fabric (NGF)** as your Gateway API implementation
- Capture north-south route intent (HTTPRoute)
- Correlate that intent with Hubble flows and generate CNP

## 0) What NGF is
NGINX Gateway Fabric implements Kubernetes Gateway API resources (GatewayClass, Gateway, HTTPRoute, etc.) with NGINX as the data plane.
Ref: https://github.com/nginx/nginx-gateway-fabric

## 1) Install Gateway API CRDs (if not present)
Gateway API CRDs are required (GatewayClass/Gateway/HTTPRoute).
Use the upstream Gateway API CRDs matching the version NGF expects.

## 2) Install NGF using Helm
Official docs show Helm install (OCI chart).
Ref: https://docs.nginx.com/nginx-gateway-fabric/install/helm/

Example from NGF "Get started" uses NodePort for listeners (works for demos):
Ref: https://docs.nginx.com/nginx-gateway-fabric/get-started/

You can switch to:
- Service type LoadBalancer (recommended on EKS)
- or keep NodePort for quick testing

## 3) Create a GatewayClass + Gateway
- GatewayClass references the NGF controller
- Gateway defines listeners (80/443)

## 4) Create HTTPRoute resources for a sample app
- HTTPRoute matches hostnames/paths
- forwards to Services

## 5) Ensure you can generate traffic
- External: curl to the LoadBalancer hostname
- Internal: traffic generator job if you want repeatable flows

## 6) Observability hooks
We will export:
- Hubble flows (east-west + north-south)
- NGINX access logs / route metrics via OTel Collector
- Optionally, watch Gateway/HTTPRoute resources to enrich "intent"

## Next
Proceed to:
- `docs/TIME_TRAVEL.md` for back-testing
- `docs/LOCAL_LLM.md` for NL explanations
- `docs/XC_EXPORT.md` for XC dashboard integration

