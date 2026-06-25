# Writeup 01 - Command Injection and Secrets

## Goal

In this lab, you will exploit a command injection vulnerability in the web application. The goal is to understand where commands are executed, which user the process runs as, and why Kubernetes Secrets can be exposed when a pod is compromised.

## Prerequisites

The application should be deployed and reachable through Minikube:

```bash
minikube service vulnerable-web -n workshop
```

Open the URL shown by Minikube.

## Step 1 - Confirm command execution

Enter the following command in the web form:

```bash
hostname
```

You should get back a name that looks like a pod name, for example:

```text
vulnerable-web-xxxxxxxxxx-yyyyy
```

This shows that the command is not running on your own machine. It is running inside the container that hosts the web application.

## Step 2 - Check the current user

Run:

```bash
whoami
```

Expected result:

```text
root
```

The application runs as root because the deployment contains:

```yaml
securityContext:
  runAsUser: 0
```

The Linux user with UID `0` is root. Inside a container, this does not automatically mean that you are root on the Kubernetes node, but it is still dangerous. If the container also has dangerous mounts, extra capabilities, or weak security policies, running as root can greatly increase the impact of a compromise.

## Step 3 - List environment variables

Run:

```bash
env
```

Look for:

```text
DB_PASSWORD=SuperSecretPassword123
API_TOKEN=WorkshopToken
```

These values come from the Kubernetes Secret object named `app-secret`.

## Why does this work?

The deployment loads both a ConfigMap and a Secret with `envFrom`:

```yaml
envFrom:
  - configMapRef:
      name: app-config

  - secretRef:
      name: app-secret
```

This means the values from `app-secret` become environment variables inside the container. If an attacker can execute commands inside the container, the attacker can also read the process environment.

Kubernetes Secrets are not magically protected from a compromised pod. They mainly help avoid storing sensitive values as plain text in normal manifests, but the application still needs access to the secret in order to use it.

## What did we learn?

- Command injection can lead to code execution inside a pod.
- `hostname` can be used to show that the command is running inside the pod.
- The pod runs as root because `runAsUser: 0` is configured.
- Secrets injected as environment variables can be read with `env`.
- An application vulnerability can quickly become a Kubernetes security issue.

## Remediation

- Remove the command injection vulnerability. Do not use `shell=True` with untrusted user input.
- Run the container as a non-root user.
- Only give the application access to the Secrets it actually needs.
- Consider mounting Secrets as files instead of environment variables if the application supports it.
- Rotate exposed secrets after a compromise.
