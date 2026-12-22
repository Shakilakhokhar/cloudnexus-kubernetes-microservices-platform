# CloudNexus — Kubernetes Microservices Platform

An end-to-end cloud-native microservices platform built using Python Flask, Docker, Kubernetes, Prometheus, and Grafana.

## Overview

CloudNexus demonstrates how independently deployable microservices can be containerized, orchestrated, monitored, and operated on Kubernetes.

The platform includes an API Gateway, three backend microservices, Kubernetes deployments, automated CI/CD, centralized monitoring, Grafana dashboards, alerting, and persistent storage.

## Architecture

```mermaid
flowchart TD
    U[User / Browser] --> G[API Gateway :5000]
    G --> US[User Service :5001]
    G --> PS[Product Service :5002]
    G --> OS[Order Service :5003]
    OS --> PS

    subgraph Kubernetes Cluster
        G
        US
        PS
        OS
        P[Prometheus :9090]
        KM[Kube State Metrics]
        M[Metrics Server]
        GR[Grafana :3000]
        P --> KM
        GR --> P
    end
```

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Containerization | Docker |
| Orchestration | Kubernetes, Kind |
| Package Management | Helm |
| Monitoring | Prometheus |
| Visualization | Grafana |
| Cluster Metrics | Metrics Server |
| Kubernetes Metrics | kube-state-metrics |
| Storage | Kubernetes PersistentVolumeClaim |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Source Control | Git, GitHub |

## Microservices

| Service | Port | Responsibility |
|---|---:|---|
| API Gateway | 5000 | Central API request routing |
| User Service | 5001 | User-related operations |
| Product Service | 5002 | Product catalog operations |
| Order Service | 5003 | Order processing |

## Project Structure

```text
kubernetes-microservices-platform/
├── frontend/
├── gateway/
├── services/
│   ├── user-services/
│   ├── product-service/
│   └── order-services/
├── k8s/
├── docs/
├── .github/
│   └── workflows/
├── app.py
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Prerequisites

- Docker
- kubectl
- Kind
- Helm
- Git

## Kubernetes Setup

Create the local Kind cluster:

```bash
kind create cluster --name cloudnexus-cluster
```

Check cluster status:

```bash
kubectl cluster-info
kubectl get nodes
```

Deploy application manifests:

```bash
kubectl apply -f k8s/
```

Check workloads:

```bash
kubectl get pods -A
kubectl get deployments -A
kubectl get services -A
```

## Access the Application

Forward the API Gateway service:

```bash
kubectl port-forward service/api-gateway 5000:5000
```

Open:

http://localhost:5000

## Monitoring

CloudNexus uses Prometheus and Grafana to monitor application and Kubernetes workloads.

### Prometheus

```bash
kubectl port-forward -n monitoring service/prometheus 9090:9090
```

Open http://localhost:9090

### Grafana

```bash
kubectl port-forward -n monitoring service/grafana 3000:3000
```

Open http://localhost:3000

Grafana dashboards include:

- CloudNexus CPU Usage
- CloudNexus Memory Usage

Configured alert rules:

- CloudNexus-High-CPU
- CloudNexus-High-Memory

### Kubernetes Resource Metrics

```bash
kubectl top nodes
kubectl top pods -A
```

## Persistent Storage

Grafana uses a Kubernetes PersistentVolumeClaim to retain application data across pod restarts.

Check storage:

```bash
kubectl get pvc -n monitoring
kubectl get pv
```

## CI/CD Pipeline

GitHub Actions automates:

1. Python syntax and YAML validation.
2. Docker image builds.
3. Publishing container images to GitHub Container Registry.
4. Kubernetes deployment through a self-hosted runner.
5. Deployment rollout verification.

Container images:

- `ghcr.io/shakilakhokhar/cloudnexus-api-gateway:latest`
- `ghcr.io/shakilakhokhar/cloudnexus-user-service:latest`
- `ghcr.io/shakilakhokhar/cloudnexus-product-service:latest`
- `ghcr.io/shakilakhokhar/cloudnexus-order-service:latest`

## Security

Implemented security controls include:

- Grafana credentials stored in Kubernetes Secrets.
- Kubernetes RBAC for monitoring access.
- Non-root application containers.
- Disabled privilege escalation and dropped Linux capabilities.
- Sensitive environment files excluded through `.gitignore`.
- Trivy configuration scanning.

Some production-hardening findings and justified exceptions remain under review.

Recommended production improvements:

- Encrypted secret management.
- Least-privilege RBAC.
- NetworkPolicy enforcement with a compatible CNI.
- Immutable image tags and image scanning.
- TLS and secure ingress configuration.
- Read-only root filesystems where application compatibility permits.

## Current Project Status

- [x] Flask microservices
- [x] Docker containerization
- [x] Kind Kubernetes cluster
- [x] Kubernetes deployments and services
- [x] API Gateway integration
- [x] Internal service communication
- [x] Prometheus monitoring
- [x] Grafana dashboards
- [x] CPU and memory alerts
- [x] Persistent Grafana storage
- [x] Metrics Server
- [x] kube-state-metrics
- [x] GitHub Actions CI/CD
- [x] GHCR image publishing
- [x] Kubernetes deployment automation
- [x] Final workload health verification
- [ ] Remaining production security hardening

## Future Improvements

- Production-grade secret management.
- Ingress and TLS.
- Centralized logging.
- NetworkPolicy enforcement.
- Advanced distributed tracing.
- Production cloud deployment.

## Author

**CloudNexus — Kubernetes Microservices Platform**

A hands-on cloud-native DevOps engineering project.