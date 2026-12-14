# Cloud and DevOps Hands-On Labs

A collection of practical Linux, Docker, Kubernetes, and Jenkins training exercises. This work complements my primary focus on **Computer Vision and Artificial Intelligence**, including deep learning, machine learning, and AI research and engineering.

The repository combines training source with runbooks reconstructed from retained VM evidence. The featured projects are a containerized employee management app and a metrics collector backed by PostgreSQL. The Kubernetes labs document a real scheduling conflict alongside successful scaling and storage checks.

## Lab index

| Area | What to explore |
|---|---|
| [Linux and automation](linux/README.md) | Bash input and control flow, Python system inspection, disk reporting, and a read-only systemd query |
| [Docker fundamentals and networking](docker/README.md) | Nginx static site, bind mounts, Compose networking, and container evidence |
| [Employee Management App](docker/compose/employee-app/README.md) | Nginx reverse proxy, Flask API, PostgreSQL, health checks, and a named data volume |
| [Health Monitoring System](docker/compose/health-monitor/README.md) | Python metrics collection, PostgreSQL persistence, and a Grafana container |
| [Flask and Redis](docker/compose/flask-redis/compose.yaml) | Service discovery and an in-memory visit counter; see the [run instructions](docker/README.md#setup-and-configuration) |
| [Docker runtime exercises](docker/runtime/README.md) | Named-volume persistence, OpenSSH client/server evidence, and Swarm replication |
| [Kubernetes and K3s](kubernetes/README.md) | Pods, Deployments, scaling, Services, Ingress, PVCs, ConfigMaps, Secrets, container startup, and resource quotas |
| [Jenkins controller](jenkins/README.md) | Local controller setup with a separate persistent home volume |
| [Runtime evidence and troubleshooting](docs/evidence.md) | Observations from the original VM, what they establish, and remaining runtime checks |

## How the infrastructure fits together

```mermaid
flowchart LR
    Client["Local browser"] --> Nginx["Nginx reverse proxy"]
    Nginx --> API["Flask employee API"]
    API --> EmployeeDB["PostgreSQL employee database"]
    Collector["Python metrics collector"] --> MetricsDB["PostgreSQL metrics database"]
    Client --> Grafana["Grafana"]
    Grafana -. "Data source would be configured separately" .-> MetricsDB
```

The Compose applications demonstrate repeatable packaging, internal service discovery, and state that survives a container lifecycle. The [Kubernetes diagram](kubernetes/README.md#architecture-and-stack) follows traffic and storage from the API and controllers to Services, Pods, and claims. The [Jenkins diagram](jenkins/README.md#architecture-and-stack) shows controller persistence.

## Verified highlights

- **Docker Swarm:** the original single-node manager reported two desired and two running Nginx tasks. A separate Docker named volume retained a 15-byte exercise file after its container stopped.
- **Kubernetes:** the live `dev/web` Deployment had five ready replicas. Two local-path PVCs were Bound. Five networking Services and the storage demo Service had ready endpoints.
- **Troubleshooting:** the standalone K3s LoadBalancer had ready backends but no assigned address. Its ServiceLB Pod could not schedule because TCP host port 80 was unavailable.
- **Compose and Jenkins:** the original Health Monitor containers were running and PostgreSQL reported healthy. The Employee App and Flask/Redis containers were stopped. A Jenkins controller was running with persistent home storage and no recoverable jobs or pipeline runs.

These observations came from the original training VM. The consolidated files passed local static checks. Ingress HTTP routing, successful SSH authentication, Grafana dashboards, Jenkins pipelines, and AWS deployments were not verified. See the [evidence and verification boundaries](docs/evidence.md).

## Getting started

Start with [Linux scripting](linux/README.md#run-and-configure), the [Flask/Redis counter](docker/README.md#setup-and-configuration), or a [K3s fundamentals lab](kubernetes/README.md#setup-and-execution). Each guide lists requirements and configuration, expected output, troubleshooting, and cleanup.

For Compose, use Docker Engine with Compose v2 or later. In the chosen project directory, create a private `.env` from the example if provided, set any required passwords, and run `docker compose config --quiet` before starting it. Building or starting a lab may require image or package downloads. Use a disposable local K3s cluster for Kubernetes work and verify your current context before applying anything. Web examples publish loopback ports; use synthetic records and dummy configuration values.

The exercises develop skills in diagnosing container dependencies, tracing traffic from an endpoint back to a workload, and interpreting storage and readiness as separate signals. The same skills can support **future AI work** such as packaging an inference service with its preprocessing dependencies, scaling model-serving replicas, monitoring latency and resource use, and automating repeatable evaluation or deployment tasks. This collection contains infrastructure training examples; it does not include a trained model or a deployed AI inference system.

## Provenance and security

The [provenance and change record](docs/provenance.md) distinguishes original training source, publication adaptations, reconstructed runbooks, and AI-assisted documentation. Files containing credentials, private state, or personal data were excluded. An uncleared Node.js download is documented as a training exercise without redistributing its code. This is a local lab collection. Review the configuration before use and keep real secrets, datasets, and application state outside version control.
