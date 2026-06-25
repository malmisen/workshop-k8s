# Kubernetes Workshop Writeups

These are the lab writeups for the vulnerable Kubernetes workshop.

Recommended order:

1. [Command Injection and Secrets](01-command-injection.md)
2. [ServiceAccount Enumeration and Privilege Escalation](02-serviceaccount-enumeration-and-privesc.md)
3. [Node Compromise via hostPath and chroot](03-hostpath-container-escape.md)

Each writeup contains:

- goal
- practical steps
- expected observations
- explanation of why it works
- suggested remediations

The labs are intended to run in a local Minikube cluster in the `workshop` namespace.
