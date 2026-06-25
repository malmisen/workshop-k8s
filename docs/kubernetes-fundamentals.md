# Kubernetes Fundamentals

This document collects high-level Kubernetes concepts and architecture notes.

## Cluster Architecture

A Kubernetes cluster consists of at least one control plane and one or more worker nodes.

### Control Plane

The control plane exposes the Kubernetes API and manages the desired state of the cluster.

Important control plane components:

- **API Server**: Exposes the Kubernetes API. Most interaction with Kubernetes goes through the API server.
- **Scheduler**: Watches for new pods that do not have an assigned node and schedules them onto suitable worker nodes.
- **Controller Manager**: Watches cluster state and makes changes when the actual state differs from the desired state.
- **etcd**: A key-value store that stores cluster state and Kubernetes object data.

### Worker Nodes

Worker nodes run application workloads.

Important worker node components:

- **Kubelet**: An agent that makes sure the required containers are running in pods.
- **Kube-proxy**: Maintains network rules on each node and helps route traffic to services and pods.
- **Container Runtime**: The software responsible for running containers, such as containerd or CRI-O.

## Nodes

Nodes are the actual machines in the cluster. They can be physical servers, virtual machines, or cloud instances.

Nodes provide compute, memory, storage, and networking capacity. Pods are scheduled onto nodes.

## Pods

A pod is the smallest deployable unit in Kubernetes.

A typical web application runs inside a container, and that container runs inside a pod on one of the worker nodes.

Pods are ephemeral. They can be created, deleted, replaced, and rescheduled. When a pod is replaced, it normally gets a new IP address.

## ReplicaSets

A ReplicaSet maintains a desired number of pod replicas.

For example:

- If a pod crashes, the ReplicaSet creates a replacement.
- If the desired replica count is `3`, the ReplicaSet tries to keep exactly three matching pods running.
- The ReplicaSet continuously works to maintain desired state.

In practice, you usually do not create ReplicaSets directly. You create Deployments, and the Deployment manages ReplicaSets for you.

## Deployments

A Deployment manages application rollouts and updates.

Deployments are commonly used because they:

- create and manage ReplicaSets
- maintain the desired number of pod replicas
- support rolling updates
- support rollbacks

## Services

Pods are temporary and their IP addresses can change. A Service provides a stable network endpoint for a set of pods.

Think of a Service as a stable virtual IP and DNS name that forwards traffic to whichever matching pods are currently healthy and running.

Services select pods by labels.

Key points:

- A Service provides a stable access point for volatile pods.
- The Service virtual IP is not tied to a normal network interface.
- Traffic is forwarded to one or more selected pods.
- Kube-proxy watches the API server and keeps service routing rules up to date.

### Service Types

#### ClusterIP

`ClusterIP` is the default Service type.

It exposes the Service inside the cluster so other workloads can access it. It does not provide direct external access.

#### NodePort

`NodePort` exposes the Service on a port on each Kubernetes node.

Traffic sent to the node IP and NodePort is forwarded to the Service.

NodePorts are usually allocated from the range `30000-32767`.

#### LoadBalancer

`LoadBalancer` asks the underlying infrastructure, usually a cloud provider, to create an external load balancer.

It is a common way to expose a Service externally in cloud environments.

#### ExternalName

`ExternalName` maps a Kubernetes Service to an external DNS name and returns a CNAME record.

## Namespaces

Namespaces are logical partitions inside a Kubernetes cluster.

They are useful for:

- organizing resources
- separating environments such as development, staging, and production
- scoping RBAC permissions
- applying resource quotas
- reusing resource names in different namespaces

Namespaces are closer to folders or projects than hardened isolation boundaries.

In a normal Kubernetes cluster, all namespaces share the same:

- API server
- etcd database
- scheduler
- controller manager

Network isolation between namespaces is not automatic. If you need network segmentation, use NetworkPolicies and a network plugin that enforces them.

## Labels

Labels are key-value pairs attached to Kubernetes resources.

Examples:

```text
app=frontend
environment=production
version=2.0
```

Labels are used to organize, filter, and select resources. They become especially powerful when combined with selectors.

## Annotations

Annotations are also key-value pairs attached to resources, but they are not used for selection.

Annotations are commonly used to:

- store metadata
- document resources
- track who changed something, when, and why
- provide configuration to tools and automation

## Volumes

A volume is a directory, possibly with data in it, that is accessible to containers in a pod.

By default, files written inside a container's filesystem are temporary and can be lost when the container restarts.

Volume categories:

- **Ephemeral volumes**: Exist for the lifetime of a pod. Useful for sharing data between containers in the same pod.
- **Persistent volumes**: Preserve data beyond the lifetime of a pod. Useful for stateful applications such as databases.

Common volume types:

- **emptyDir**: An empty directory created for a pod. It exists only for the lifetime of the pod.
- **hostPath**: Mounts a file or directory from the node's filesystem.
- **configMap**: Provides configuration data to a pod.
- **secret**: Provides sensitive data to a pod.
- **nfs**: Mounts an existing NFS share.
- **persistentVolumeClaim**: Claims storage from a PersistentVolume.

Volumes are defined under `spec.volumes` and mounted into containers with `spec.containers[].volumeMounts`.

### PersistentVolumes

PersistentVolume objects can be created manually or automatically.

#### Static Provisioning

With static provisioning, the storage device is created first. A `PersistentVolume` object is then created manually to reference that storage.

#### Dynamic Provisioning

With dynamic provisioning, a `PersistentVolumeClaim` references a `StorageClass`. Kubernetes then provisions a suitable `PersistentVolume` automatically.

#### StorageClass

A `StorageClass` defines how storage should be provisioned, including performance, backend, and other storage-specific settings.

Example `PersistentVolume`:

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: db-pv
spec:
  capacity:
    storage: 1Gi
  accessModes:
    - ReadWriteOnce
  hostPath:
    path: /data/db
```

## ConfigMaps

A ConfigMap stores non-secret configuration data separately from application containers.

A useful mental model:

- Application image: the code
- ConfigMap: the settings, environment variables, or config files the application uses

This separation matters because configuration can change without rebuilding the container image.

Common ConfigMap contents:

- environment variables
- application settings
- feature flags
- configuration files
- command-line arguments
- URLs and endpoints
- log levels

## Secrets

Kubernetes Secrets store sensitive data that workloads need to use.

Important notes:

- Secrets are not automatically safe from a compromised pod.
- Secrets may be stored in etcd unencrypted by default, depending on cluster configuration.
- Encryption at rest for etcd can be configured.
- RBAC should restrict who can create, view, and modify Secrets.
- External secret managers, such as AWS Secrets Manager or HashiCorp Vault, are often used for stronger secret management.
- Tools such as External Secrets Operator can sync external secrets into Kubernetes.

## Quick Mental Model

- **Nodes**: Infrastructure, such as servers or virtual machines.
- **Pods**: Application containers.
- **ReplicaSets**: Maintain pod count.
- **Deployments**: Manage updates, rollbacks, and ReplicaSets.
- **Services**: Stable access points for pods.
- **Namespaces**: Logical organization and RBAC/resource scoping.
- **ConfigMaps**: Non-secret configuration.
- **Secrets**: Sensitive configuration values.
