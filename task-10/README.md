# Task 10 — Roll out a new version and roll it back

## Understand

Deployments aren't one-time — you ship changes constantly. Kubernetes does
**rolling updates** (replaces pods gradually, zero downtime) and keeps a history
so you can **roll back** instantly when something breaks. This is the payoff of
everything you built.

## Solve

Replace your app with the v2 version from this folder, rebuild, and roll it out:

```bash
cd ~/devops-lab
cp /path/to/devops-course/task-10/app.py .   # this is the v2 message

docker build -t devops-lab:v2 .
kind load docker-image devops-lab:v2 --name devops-lab

kubectl set image deployment/devops-lab web=devops-lab:v2
kubectl rollout status deployment/devops-lab     # watch it finish
```

## Verify

**Confirm the update:**

```bash
kubectl port-forward service/devops-lab 8080:80 &
curl -s localhost:8080      # expect: Hello from DevOps lab v2
```

**Now roll back:**

```bash
kubectl rollout undo deployment/devops-lab
kubectl rollout status deployment/devops-lab
curl -s localhost:8080      # expect: Hello from DevOps lab v1 again
```

**Check history:**

```bash
kubectl rollout history deployment/devops-lab
# expect: multiple revisions listed
```

✅ **Done when** you saw v2 serve, then v1 return after rollback — with no downtime.

## 📸 Screenshot

Capture the terminal showing the **v2 curl, then the rollback, then the v1 curl**
in sequence (one scrolled-up view is fine). Save as:

```
task-10/screenshots/rollout-rollback.png
```
