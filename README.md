# k8s-service-failover-system

## Overview
Research project for primary/backup service failover in Kubernetes. It monitors health and chooses an active service target.

## Architecture
- Health checks probe primary and backup services
- Routing state is written to a JSON artifact or future ConfigMap
- Ingress or proxy layer consumes the active target

## Components
- `controller/failover.py`
- `manifests/services.yaml`

## Prerequisites
- Python 3.9+
- Optional local health endpoints on ports 8081 and 8082 for demo execution

## Local / Dev Notes
```bash
python3 controller/failover.py
```

## Kubernetes Manifests
Example Service definitions for primary and backup workloads are included.

## Configuration
Edit endpoint URLs in `controller/failover.py` to match your test setup.

## Implemented vs Conceptual
Implemented: health-based active target selection and persisted routing state.
Conceptual: seamless proxy reconfiguration and deep health scoring.

## Limitations
- Basic HTTP health checks only
- No retries/backoff hysteresis in current logic

## Safety Notes
Automatic failover can hide deeper incidents; keep clear alerting in place.
