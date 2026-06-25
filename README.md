# How to Run

*Build the vulnerable application image*
```
cd app
docker build -t vulnerable-web:latest .
```

*Load image into Minikube*
```
minikube image load vulnerable-web:latest
```
*Create namespace*
```
kubectl create namespace workshop
kubectl get ns
kubectl config set-context --current --namespace=workshop
```

*Apply RBAC*
```
kubectl apply -f rbac/serviceaccount.yaml
kubectl apply -f rbac/role.yaml
kubectl apply -f rbac/rolebinding.yaml
kubectl apply -f rbac/admin-serviceaccount.yaml
kubectl apply -f rbac/admin-clusterrolebinding.yaml
kubectl get serviceaccount -n workshop
```

*Apply configuration and secrets*
```
kubectl apply -f configmaps/app-config.yml
kubectl apply -f secrets/app-secret.yml
kubectl get configmap,secret -n workshop
```

*Deploy Application*
```
kubectl apply -f deployments/vulnerable-web.yml
kubectl get deployments -n workshop
kubectl get pods -n workshop
```

*Deploy service*
```
kubectl apply -f deployments/vulnerable-web-service.yaml
kubectl get svc -n workshop
```

*Deploy internal admin application*
```
kubectl apply -f deployments/internal-admin.yml
kubectl apply -f deployments/internal-admin-service.yaml
kubectl get pods,svc -n workshop
```

*Access the application*
```
minikube service vulnerable-web -n workshop
```

*Verify full system*
```
kubectl get all -n workshop
```

Expected output:
- deployment
- replicaset
- pod
- service
- serviceaccount

*Lab writeups*

Writeups for the security labs are available in [writeups/](writeups/).

*Reference notes*

General Kubernetes notes are available in [docs/kubernetes-fundamentals.md](docs/kubernetes-fundamentals.md).

Useful Kubernetes commands are available in [docs/kubectl-commands.md](docs/kubectl-commands.md).
