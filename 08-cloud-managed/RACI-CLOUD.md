# Shared responsibility — kind vs managed Kubernetes

| Concern | kind (this lab) | Managed K8s (EKS/GKE/AKS) | Notes / who gets paged |
|---------|-----------------|---------------------------|------------------------|
| API server / control plane | Local kind | Provider | |
| etcd durability | Ephemeral | Provider | |
| Worker capacity | Fixed kind nodes | Node groups / Autopilot | |
| Cluster upgrades | Recreate | Planned upgrade window | |
| CNI / networking | kind CNI | Provider CNI + your NetworkPolicies | |
| Load balancer | NodePort | Cloud LB / Ingress | |
| Persistent volumes | Often emptyDir/local | Cloud disks / CSI | |
| IAM / authn to cloud APIs | N/A | IRSA / Workload Identity | |
| Cost controls | Free | Quotas, rightsizing | |

## Managed database notes

- Engine choice:
- HA / Multi-AZ:
- Backup / PITR:
- How the app would get credentials in K8s:
