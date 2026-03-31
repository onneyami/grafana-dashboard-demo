# Grafana Dashboard for Application Metrics

This project demonstrates how to set up a complete monitoring stack for a Kubernetes application, exposing metrics to Prometheus and visualizing them in Grafana.

## Purpose

- Learn to instrument applications with Prometheus metrics.
- Deploy kube-prometheus-stack (Prometheus + Grafana).
- Create a custom Grafana dashboard with key metrics:
  - Requests per second (RPS)
  - Request latency (p95, p99)
  - Error rate (5xx)
  - CPU and memory usage of pods

## Technologies

- Kubernetes (kind)
- Prometheus
- Grafana
- Python (Flask, prometheus_client)
- Helm
- Git

## Setup Instructions

### 1. Create kind cluster

```bash
./scripts/create-cluster.sh
```

### 2. Install monitoring stack (Prometheus + Grafana)

```
./scripts/install-monitoring.sh
```

Wait for all pods to be ready (can take a few minutes).

### 3. Deploy demo app

```
./scripts/deploy-app.sh
```

### 4. Verify metrics

Port-forward Prometheus:

```
kubectl port-forward -n monitoring svc/prometheus-operated 9090:9090
```

Visit **`http://localhost:9090` and query** `http_requests_total`.

### 5. Access Grafana

```
./scripts/port-forward-grafana.sh
```

Open `http://localhost:3000` (admin/admin). The dashboard should be automatically imported under "Applications > Demo App Metrics".

### 6. Generate load

In another terminal:

```
kubectl port-forward -n demo svc/demo-app 8080:80
./scripts/generate-load.sh
```

Watch the dashboard update in real-time.
