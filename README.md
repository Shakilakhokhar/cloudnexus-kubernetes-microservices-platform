# CloudNexus — Kubernetes Microservices Platform

An end-to-end cloud-native microservices platform built with Python Flask, Docker, Kubernetes, Prometheus, and Grafana.

## Overview

CloudNexus demonstrates how independently deployable microservices can be containerized, orchestrated, monitored, and operated on Kubernetes.

The platform includes an API Gateway, three backend microservices, Kubernetes deployments, centralized monitoring, Grafana dashboards, alerting, and persistent storage.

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
| Monitoring | Prometheus |
| Visualization | Grafana |
| Cluster Metrics | Metrics Server |
| Kubernetes Metrics | kube-state-metrics |
| Storage | Kubernetes PersistentVolumeClaim |
| Source Control | Git, GitHub |

## Microservices

| Service | Port | Responsibility |
|---|---:|---|
| API Gateway | 5000 | Entry point for API requests |
| User Service | 5001 | User-related operations |
| Product Service | 5002 | Product-related operations |
| Order Service | 5003 | Order-related operations |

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

Check workloads and services:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
```

## Access the Application

Forward the API Gateway service:

```bash
kubectl port-forward service/api-gateway 5000:5000
```

Open:

http://localhost:5000

## Monitoring

CloudNexus uses Prometheus and Grafana to monitor Kubernetes workloads.

**Prometheus**

```bash
kubectl port-forward -n monitoring service/prometheus 9090:9090
```

Open http://localhost:9090

**Grafana**

```bash
kubectl port-forward -n monitoring service/grafana 3000:3000
```

Open http://localhost:3000

Grafana dashboards include:

- CloudNexus CPU Usage
- CloudNexus Memory Usage

Configured alert rules include:

- CloudNexus-High-CPU
- CloudNexus-High-Memory

## Persistent Storage

Grafana uses a Kubernetes PersistentVolumeClaim to retain its application data across pod restarts.

Check storage:

```bash
kubectl get pvc -n monitoring
kubectl get pv
```

## Kubernetes Metrics

Check node and pod resource usage:

```bash
kubectl top nodes
kubectl top pods -A
```

## Security

- Grafana admin password is stored in a Kubernetes Secret rather than directly in the Deployment manifest.
- Kubernetes RBAC is configured for monitoring access.
- Sensitive environment files are excluded through `.gitignore`.

For production environments, use encrypted secret management, restricted RBAC, image version pinning, network policies, and TLS.

## Current Project Status

- [x] Flask microservices
- [x] Docker containerization
- [x] Kind Kubernetes cluster
- [x] Kubernetes deployments and services
- [x] API Gateway integration
- [x] Kubernetes monitoring integration
- [x] Prometheus monitoring
- [x] Grafana dashboards
- [x] CPU and memory alerts
- [x] Persistent Grafana storage
- [x] Automated CI/CD pipeline
- [ ] Production security hardening
- [ ] Final testing and documentation

## Future Improvements

- Automated Docker image builds
- Container image scanning
- Production-grade secret management
- Ingress and TLS
- Centralized logging

## Author

CloudNexus — Kubernetes Microservices Platform

A hands-on cloud-native DevOps engineering project.
