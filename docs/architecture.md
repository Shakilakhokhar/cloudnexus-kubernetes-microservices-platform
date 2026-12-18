# CloudNexus Architecture

## 1. Overview

CloudNexus is a Kubernetes-based microservices platform. Each backend service runs independently in a Docker container and is deployed as a Kubernetes workload.

## 2. Application Architecture

```mermaid
flowchart TD
    Client[Browser / Client]
    Gateway[API Gateway :5000]
    User[User Service :5001]
    Product[Product Service :5002]
    Order[Order Service :5003]

    Client --> Gateway
    Gateway --> User
    Gateway --> Product
    Gateway --> Order
    Order --> Product
```

## 3. Kubernetes Infrastructure

The application runs inside a local Kind Kubernetes cluster named `cloudnexus-cluster`.

Core Kubernetes resources:

- Deployments manage application pods.
- Services provide stable internal networking.
- Service discovery enables communication between microservices.
- ConfigMaps provide application configuration.
- ServiceAccounts and RBAC control Kubernetes API access.

## 4. Monitoring Architecture

```mermaid
flowchart TD
    Nodes[Kubernetes Nodes]
    Pods[Application Pods]
    KSM[kube-state-metrics]
    MS[Metrics Server]
    Prom[Prometheus]
    Grafana[Grafana]

    Nodes --> MS
    Pods --> KSM
    Nodes --> Prom
    Pods --> Prom
    KSM --> Prom
    Prom --> Grafana
```

Prometheus collects metrics from Kubernetes components and workloads. Grafana queries Prometheus and displays CPU and memory dashboards with configured alert rules.

## 5. Persistent Storage

Grafana uses a PersistentVolumeClaim named `grafana-pvc` in the `monitoring` namespace.

The claim provides persistent storage mounted at:

`/var/lib/grafana`

This allows Grafana data to survive pod replacement and restart.

## 6. Network Access

| Component | Port |
|---|---:|
| API Gateway | 5000 |
| User Service | 5001 |
| Product Service | 5002 |
| Order Service | 5003 |
| Prometheus | 9090 |
| Grafana | 3000 |

Local access is provided through Kubernetes port forwarding.

## 7. Security Considerations

- Kubernetes Secret stores the Grafana admin password.
- RBAC limits Kubernetes API access.
- Grafana user sign-up is disabled.
- Production deployment should add TLS, network policies, image scanning, and stronger secret management.
