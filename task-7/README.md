# Task 7 — Expose the app with a Service and reach it

## Understand

Pods are disposable and get random IPs. A **Service** gives them one stable
address and load-balances across them. This is how anything reaches your app
reliably even as pods come and go.

## Solve

Copy `service.yaml` from this folder into `k8s/` and apply it:

```bash
cp /path/to/devops-course/task-7/service.yaml k8s/
kubectl apply -f k8s/service.yaml
kubectl port-forward service/devops-lab 8080:80
```

## Verify

In another terminal:

```bash
curl -s localhost:8080   # expect: Hello from DevOps lab v1
```

Now prove **self-healing** — delete a pod and watch k8s replace it:

```bash
kubectl get pods                    # note a pod name
kubectl delete pod <one-pod-name>
kubectl get pods                    # expect: still 2 Running (one freshly recreated)
```

✅ **Done when** curl works through the Service *and* a deleted pod is auto-replaced.

Commit: `git add k8s && git commit -m "Task 7: service" && git push`

## 📸 Screenshot

Capture the **before/after `kubectl get pods`** around the delete (showing a new
pod age), plus the successful curl. Save as:

```
task-7/screenshots/service-selfhealing.png
```
