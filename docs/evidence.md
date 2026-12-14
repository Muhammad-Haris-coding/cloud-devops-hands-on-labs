# Runtime evidence and troubleshooting

These are observations from the original Ubuntu training VM on December 14, 2026. The commands for reproducing the exercises are in the linked guides. This summary omits credentials, internal addresses, container identifiers, and raw logs.

| Exercise | Observed on the original VM | Boundary |
|---|---|---|
| [Docker Swarm](../docker/runtime/README.md#swarm-replication) | One active manager, two desired and two running Nginx tasks for `swarm-test`. | The service state was verified. An HTTP response and the result of an earlier rollback were unverified. |
| [Volume persistence](../docker/runtime/README.md#named-volume-persistence) | `demo_data` retained a 15-byte `first.txt` after the exercise container stopped. | The public runbook uses a synthetic file. |
| [OpenSSH](../docker/runtime/README.md#openssh-client-and-server) | Two stopped Ubuntu containers shared a bridge network. Configuration and history categories established setup and connection attempts. | Successful SSH authentication was unverified. |
| [Compose apps](../docker/README.md) | The Health Monitor’s collector, PostgreSQL, and Grafana containers were running. PostgreSQL reported healthy. Employee App and Flask/Redis retained stopped Compose containers. Four application files matched their copies inside the containers, including the excluded downloaded Node sample. | No Grafana dashboards or data sources were present in the database inspected. New Compose configurations were validated statically. |
| [Kubernetes scaling](../kubernetes/README.md) | `dev/web` had five desired and five ready replicas. The saved Deployment declares three. | The source keeps its original replica count. |
| [Kubernetes persistent storage](../kubernetes/README.md) | `dev/web-data` and `storage-demo/web-pvc` were Bound to local-path PVs. Both storage Deployments had one ready replica. | Claim binding does not measure directory contents or test an application restore. |
| [Services and Ingress](../kubernetes/README.md) | Networking Services had ready endpoint counts of two for employee, three for frontend, two for company, two for finance, and two for HR. The storage Service had one. Traefik assigned an address to the Ingress, with two configured backends. | Endpoint and Ingress metadata were verified. HTTP routing was untested. |
| [Jenkins](../jenkins/README.md) | Jenkins 2.580.3 was running with security enabled, two executors, and a persistent home. The inspected home had no job configs, build records, or workspace. | This supports a controller setup exercise. There is no recovered pipeline. |

## Case study: healthy backends, pending LoadBalancer

The K3s `company-lb` Service showed two ready endpoints without a LoadBalancer address. The generated ServiceLB Pod was Pending, and its scheduling condition identified unavailable **TCP host port 80**. The existing Traefik LoadBalancer helper was ready. The failing layer was port allocation on the single node. Backend readiness and external reachability each required their own check.

In a disposable K3s reproduction, compare `kubectl get svc,endpointslices -n networking-lab` with the generated ServiceLB Pod’s scheduler conditions in `kube-system`. Before changing the workload, decide whether traffic should use the existing Ingress controller, a different host port, or a node with available ports. None of those changes was applied during the audit.

## Case study: source versus live scaling

The saved manifest in the [fundamentals lab](../kubernetes/labs/01-fundamentals/04-deployment.yaml) declares three replicas. During the VM audit, Deployment status reported five desired and five ready. Retaining both facts makes the evidence reproducible without rewriting the training source to match a later runtime change.

## What remains untested

The consolidated repository was checked without starting or building containers, applying manifests, exercising auth, or sending requests to lab services. The new Compose configurations, Grafana data-source setup, Ingress HTTP flow, and any new Jenkins jobs need their own runtime validation. No AWS deployment was found. Mermaid diagrams received static structure and link checks; rendering can be reviewed in the private repository.
