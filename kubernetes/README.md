# K3s Hands-On Labs

Seven YAML exercises cover the resource, networking, and storage behavior of a local K3s cluster. Each lab focuses on a question that comes up when debugging real workloads, such as whether a Service has ready endpoints, whether persistent storage is bound, or why a load balancer cannot schedule.

**Learning objectives** include reading Deployment status, comparing resource declarations with live state, tracing traffic through Services, and understanding local-path storage, configuration injection, startup options, and quotas.

## Architecture and stack

```mermaid
flowchart LR
    K["kubectl"] --> API["K3s API and controllers"]
    API --> Deploy["Deployments and Pods"]
    Traefik["Traefik Ingress"] --> Service["Kubernetes Services"]
    Service --> Deploy
    Deploy --> Claim["PVC"]
    Claim --> PV["Local-path PV"]
```

The labs use Kubernetes manifests, `kubectl`, K3s, Traefik, ServiceLB, local-path storage, Nginx, BusyBox, and Redis.

| Path | Focus |
|---|---|
| `labs/01-fundamentals` | Namespaces, single- and multi-container Pods, and a Deployment |
| `labs/02-networking` | ClusterIP, NodePort, LoadBalancer, and two Ingress backends |
| `labs/03-basic-storage` | An Nginx Deployment using a PVC in `dev` |
| `labs/04-pvc-demo` | Local-path PVC, Pod, ClusterIP Service, and optional Deployment |
| `labs/05-config-and-secrets` | ConfigMap and Secret access through files and references |
| `labs/06-container-startup` | Container commands, arguments, environment, and Downward API |
| `labs/07-resource-quotas` | CPU and memory requests and limits under a ResourceQuota |

## Setup and execution

Use a disposable local K3s cluster. Check `kubectl config current-context` before running any mutating command. These names match exercises on the audited VM. Use a separate lab cluster to avoid changing those original resources. Apply namespaces first and wait for them to be created before applying namespaced objects.

```bash
kubectl apply -f labs/01-fundamentals/namespace.yaml
kubectl apply -f labs/01-fundamentals/POD.yaml -f labs/01-fundamentals/04-deployment.yaml
kubectl get pods,deployments -n dev

kubectl apply -f labs/02-networking/namespace.yaml
kubectl apply -R -f labs/02-networking
kubectl get deploy,svc,ingress,endpointslices -n networking-lab

kubectl apply -f labs/03-basic-storage/06_file.yaml
kubectl apply -f labs/04-pvc-demo/01-namespace.yaml
kubectl apply -f labs/04-pvc-demo/02-pvc.yaml
kubectl apply -f labs/04-pvc-demo/03-pod.yaml -f labs/04-pvc-demo/04-service.yaml
kubectl get pvc -n storage-demo
kubectl get pv
```

For the optional PVC Deployment, apply `05-deployment-optional.yaml` in place of the standalone Pod. Keep the lab single-node because `local-path` data belongs to the provisioned node. Both claims request 1 GiB. That request does not measure bytes stored.

The Ingress uses `hr.example.test` and `finance.example.test` as documentation names. For a local HTTP check, map those names to your lab node using a controlled local resolver or pass an explicit host mapping to your HTTP client. Verify Ingress class, backend endpoints, and the assigned address before testing.

For the configuration lab, create the namespace, apply the ConfigMap, and make a private working copy of the Secret template. Populate all three values with dummy lab data in a local editor and keep the file ignored. Apply it before the Pod. The modified Pod prints a generic presence message and never echoes values.

```bash
kubectl apply -f labs/05-config-and-secrets/01-namespace.yaml
kubectl apply -f labs/05-config-and-secrets/02-configmap.yaml
install -m 600 labs/05-config-and-secrets/03-secret.example.yaml   labs/05-config-and-secrets/03-secret.local.yaml
# Fill the private copy before continuing.
kubectl apply -f labs/05-config-and-secrets/03-secret.local.yaml
kubectl apply -f labs/05-config-and-secrets/04-pod.yaml
kubectl logs -n config-secret-demo config-secret-pod
```

For each startup subdirectory, apply its `01-namespace.yaml` first, then `02-pod.yaml`. Read that Pod's logs. For the quota lab, apply the namespace, the quota, then `03-api.yaml` and `04-worker.yaml` in order. Check `kubectl describe resourcequota team-budget -n desc-quota-lab`. The two Pods fill the count and CPU request budget in the manifest.

## Verification and troubleshooting

| Check | Original VM evidence |
|---|---|
| Scaling | `dev/web` had **5 of 5 replicas ready**, while the saved file declares three. |
| Storage | `dev/web-data` and `storage-demo/web-pvc` were **Bound** and both storage Deployments were **1 of 1 ready**. |
| Endpoint readiness | Five networking Services reported ready endpoint counts of **2, 2, 2, 3, and 2**. The storage Service reported **1**. |
| Ingress | Traefik assigned an address and the resource referenced both backends. HTTP routing was untested. |
| LoadBalancer | `company-lb` had two ready backend endpoints and no assigned address. Its ServiceLB Pod was unschedulable because TCP host port 80 was unavailable. |

For an empty EndpointSlice, check the Service selector, Pod labels, and readiness. For a pending PVC, inspect the default StorageClass and provisioner. For a pending LoadBalancer with ready endpoints, inspect the ServiceLB Pod’s scheduler conditions before changing the backend. These manifests represent training resources. Use dummy configuration values and keep kubeconfigs and persistent data private.

## Cleanup and learning outcomes

On the disposable cluster, remove the resources that you created by deleting the corresponding manifests. Delete lab namespaces only after checking what else they contain. The original local-path PVs used reclaim policy `Delete`, so preserve data before deleting PVCs or namespaces. This lab series demonstrates how to reason from deployment status, endpoints, storage binding, and scheduler evidence without relying only on a green Pod status.
