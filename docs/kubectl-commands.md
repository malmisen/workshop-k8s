# Kubernetes Commands Cheat Sheet

This document collects useful Kubernetes, Minikube, kind, and kubectl commands.

## kind

Check the installed kind version:

```bash
kind version
```

Create a local kind cluster:

```bash
kind create cluster --name demo
```

## Minikube

Start Minikube:

```bash
minikube start
```

Check the installed Minikube version:

```bash
minikube version
```

Open a Service through Minikube:

```bash
minikube service <service-name> -n <namespace>
```

## Common kubectl Commands

Get basic information about objects:

```bash
kubectl get <resource>
```

Create or update resources from manifest files:

```bash
kubectl apply -f <file-or-directory>
```

Create a new object:

```bash
kubectl create <resource>
```

Show detailed information about an object:

```bash
kubectl describe <resource> <name>
```

Delete an object:

```bash
kubectl delete <resource> <name>
```

Apply a manifest:

```bash
kubectl apply -f .\demo-app.yaml
```

Get common workload resources:

```bash
kubectl get deployments
kubectl get replicasets
kubectl get pods
kubectl get all
```

Get services:

```bash
kubectl get services
```

## Namespaces

Create a namespace:

```bash
kubectl create namespace <namespace>
```

Use a namespace as the default namespace for the current context:

```bash
kubectl config set-context --current --namespace=<namespace>
```

List resources in a namespace:

```bash
kubectl get pods -n <namespace>
kubectl get all -n <namespace>
```

List pods across all namespaces:

```bash
kubectl get pods -A
```

## Deployments and Services

Create a deployment:

```bash
kubectl create deployment myapp --image=nginx:1.23.4-alpine --port=80
```

Expose a deployment as a NodePort service:

```bash
kubectl expose deployment demo-app --port=80 --type=NodePort
```

Create a ClusterIP service:

```bash
kubectl create service clusterip myapp --tcp=80:80
```

Create a deployment and expose it with a generator-style command:

```bash
kubectl run ghost --image=ghost:1.7 --port 2368 --expose=true
```

Edit a service:

```bash
kubectl edit service myapp
```

## Generate YAML Manifests

Create a pod manifest without creating the pod:

```bash
kubectl run backend \
  --image=nginx:1.23.4-alpine \
  -o yaml \
  --dry-run=client \
  --restart=Never > pod.yaml
```

## Labels and Selectors

Get pods by label in a namespace:

```bash
kubectl get pods -n development -l app=frontend
```

Get pods by label across all namespaces:

```bash
kubectl get pods -A -l app=frontend
```

Use a selector across all namespaces:

```bash
kubectl get pods --all-namespaces --selector environment=production
```

## Annotations

View annotations and detailed pod metadata:

```bash
kubectl describe pods -n development -l app=frontend
```

## Debugging

Describe a pod:

```bash
kubectl describe pod <pod-name> -n <namespace>
```

Get events:

```bash
kubectl get events
```

Filter events for a specific term:

```bash
kubectl get events | grep web | grep image
```

On Windows PowerShell, use:

```powershell
kubectl get events | Select-String web | Select-String image
```

View logs:

```bash
kubectl logs <pod-name> -n <namespace>
```

Follow logs:

```bash
kubectl logs -f <pod-name> -n <namespace>
```

## Exec into Containers

Open an interactive shell in a pod:

```bash
kubectl exec -it <pod-name> -- /bin/sh
```

Run a command inside a pod:

```bash
kubectl exec <pod-name> -- env
```

## Temporary Pods

Create a temporary BusyBox pod to test network access by IP:

```bash
kubectl run tmp \
  --image=busybox \
  --restart=Never \
  -it \
  --rm \
  -- wget 10.102.15.20:80
```

Create a temporary BusyBox pod to test network access by Service name:

```bash
kubectl run tmp \
  --image=busybox \
  --restart=Never \
  -it \
  --rm \
  -- wget myapp:80
```

Another example:

```bash
kubectl run busybox \
  --image=busybox \
  --rm \
  -it \
  --restart=Never \
  -- wget 10.1.0.41
```

## ConfigMaps

Create a ConfigMap from a literal value:

```bash
kubectl create configmap db-config --from-literal=db=staging
```

Create a ConfigMap from an environment file:

```bash
kubectl create configmap db-config --from-env-file=config.env
```

Create a ConfigMap from a single file:

```bash
kubectl create configmap db-config --from-file=config.txt
```

Create a ConfigMap from a directory:

```bash
kubectl create configmap db-config --from-file=app-config
```

## Secrets

Create a generic Secret from a literal value:

```bash
kubectl create secret generic db-creds --from-literal=pwd=s3cre!
```

Create a Docker registry Secret:

```bash
kubectl create secret docker-registry my-secret --from-file=.dockerconfigjson=~/.docker/config.json
```

Create a TLS Secret:

```bash
kubectl create secret tls accounting-secret --cert=accounting.crt --key=accounting.key
```

## Workshop-Specific Commands

Build the vulnerable application image:

```bash
cd app
docker build -t vulnerable-web:latest .
cd ..
```

Load the image into Minikube:

```bash
minikube image load vulnerable-web:latest
```

Create and use the workshop namespace:

```bash
kubectl create namespace workshop
kubectl config set-context --current --namespace=workshop
```

Apply the workshop resources:

```bash
kubectl apply -f rbac/serviceaccount.yaml
kubectl apply -f rbac/role.yaml
kubectl apply -f rbac/rolebinding.yaml
kubectl apply -f rbac/admin-serviceaccount.yaml
kubectl apply -f rbac/admin-clusterrolebinding.yaml
kubectl apply -f configmaps/app-config.yml
kubectl apply -f secrets/app-secret.yml
kubectl apply -f deployments/vulnerable-web.yml
kubectl apply -f deployments/vulnerable-web-service.yaml
kubectl apply -f deployments/internal-admin.yml
kubectl apply -f deployments/internal-admin-service.yaml
```

Verify the workshop resources:

```bash
kubectl get all -n workshop
kubectl get serviceaccount -n workshop
kubectl get configmap,secret -n workshop
```
