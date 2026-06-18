# Task 6 — Deploy the app to Kubernetes

## Understand

You don't `docker run` in k8s. You *declare what you want* in YAML — a Deployment
means "keep N copies of this image running" — and k8s makes reality match. This
**declarative** mindset is the core of DevOps.

## Solve

First, let your kind cluster use the local image:

```bash
cd ~/devops-lab
kind load docker-image devops-lab:v1 --name devops-lab
```

Copy `deployment.yaml` from this folder into a `k8s/` subfolder and apply it:

```bash
mkdir -p k8s
cp /path/to/devops-course/task-6/deployment.yaml k8s/
kubectl apply -f k8s/deployment.yaml
```

## Verify

```bash
kubectl get pods
# expect: 2 pods, STATUS = Running, READY 1/1
```

Inspect one for detail: `kubectl describe pod <name>`.

✅ **Done when** both pods are `Running` and `1/1` ready.

Commit: `git add k8s && git commit -m "Task 6: k8s deployment" && git push`

## 📸 Screenshot

Capture **`kubectl get pods`** showing 2 Running pods. Save as:

```
task-6/screenshots/pods-running.png
```
