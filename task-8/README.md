# Task 8 — Add health checks (liveness & readiness probes)

## Understand

k8s can't tell if your app is *actually* healthy unless you tell it how to check.

- **Readiness probe** = "ok to receive traffic." Until it passes, no traffic is sent.
- **Liveness probe** = "restart me if I'm hung."

Without these, k8s happily routes users to broken pods. Both will hit the
`/health` endpoint your app already serves.

## Solve

Edit `k8s/deployment.yaml`. Under the container's `ports:` block, add the probes
(see `probes-snippet.yaml` in this folder for the exact text and indentation):

```yaml
          readinessProbe:
            httpGet:
              path: /health
              port: 8080
            initialDelaySeconds: 2
            periodSeconds: 5
          livenessProbe:
            httpGet:
              path: /health
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 10
```

Apply:

```bash
kubectl apply -f k8s/deployment.yaml
```

## Verify

```bash
kubectl get pods
# expect: pods reach READY 1/1 only after readiness passes

kubectl describe pod <name> | grep -E "Liveness|Readiness"
# expect: both probes listed as http-get .../health
```

✅ **Done when** the probes appear in `describe` and pods are `READY 1/1`.

Commit: `git add k8s && git commit -m "Task 8: health probes" && git push`

## 📸 Screenshot

Capture the **`kubectl describe pod` output showing the Liveness and Readiness
probe lines**. Save as:

```
task-8/screenshots/probes.png
```
