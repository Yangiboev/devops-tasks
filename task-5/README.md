# Task 5 — Create a local Kubernetes cluster

## Understand

Kubernetes (k8s) runs and manages containers across machines. You don't need real
servers to learn it — `kind` ("Kubernetes IN Docker") runs a full cluster inside
Docker on your laptop.

## Solve

```bash
kind create cluster --name devops-lab
kubectl cluster-info --context kind-devops-lab
```

## Verify

```bash
kubectl get nodes
# expect: one node, STATUS = Ready
```

If the node shows `NotReady`, wait ~30 seconds and re-run.

✅ **Done when** the node shows `Ready`.

## 📸 Screenshot

Capture the terminal showing **`kubectl get nodes` with STATUS = Ready**. Save as:

```
task-5/screenshots/cluster-ready.png
```
