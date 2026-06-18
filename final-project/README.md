# Final Project — Verify Everything & Submit Your Proof

You've carried one app from your laptop all the way to a self-healing, auto-built,
roll-back-able Kubernetes deployment. Here you prove the whole pipeline works
end-to-end **as one system**, then submit your screenshots.

## What you built

```
Laptop app → Git → Docker image → Registry → Kubernetes
                         ↑                         ↑
                  GitHub Actions CI         Service + health probes
                                            + rolling updates / rollback
```

---

## Part A — End-to-end live test (do this in one sitting)

This single sequence exercises CI, the registry, k8s, the Service, probes, and a
rolling update together. Run it and watch each piece react.

1. **Make a real change.** In `~/devops-lab/app.py`, change the message to
   `Hello from DevOps lab v3`.

2. **Commit and push** — this should trigger CI automatically:
   ```bash
   git add app.py && git commit -m "Final: v3" && git push
   ```
   Watch the **Actions** tab go green and produce a new SHA-tagged image.

3. **Build, load, and roll out v3** to your cluster:
   ```bash
   docker build -t devops-lab:v3 .
   kind load docker-image devops-lab:v3 --name devops-lab
   kubectl set image deployment/devops-lab web=devops-lab:v3
   kubectl rollout status deployment/devops-lab
   ```

4. **Confirm live, then kill a pod** to prove self-healing under the new version:
   ```bash
   kubectl port-forward service/devops-lab 8080:80 &
   curl -s localhost:8080            # expect: Hello from DevOps lab v3
   kubectl delete pod <one-pod>      # k8s recreates it
   kubectl get pods                  # expect: still 2 Running
   curl -s localhost:8080            # expect: still v3 — no downtime
   ```

5. **Roll back and confirm:**
   ```bash
   kubectl rollout undo deployment/devops-lab
   curl -s localhost:8080            # expect: previous version returns
   ```

✅ **You pass when:** the push triggered a green CI run, v3 served live, a deleted
pod was auto-replaced with zero downtime, and rollback restored the prior version.

---

## Part B — Self-assessment

You've truly learned this if you can explain, **without notes**:

- [ ] Why a container is more reproducible than running `python app.py` directly.
- [ ] The difference between a Pod, a Deployment, and a Service.
- [ ] What readiness vs liveness probes do, and what breaks without them.
- [ ] Why a registry is required for a multi-machine cluster.
- [ ] What a rolling update does and how rollback stays instant.

---

## Part C — Submit your screenshots ✅📸

Each task asked you to capture proof. Confirm all of them exist:

| Task | File that must exist |
|---|---|
| 1 | `task-1/screenshots/curl-output.png` |
| 2 | `task-2/screenshots/github-repo.png` |
| 3 | `task-3/screenshots/docker-run.png` |
| 4 | `task-4/screenshots/registry-push.png` |
| 5 | `task-5/screenshots/cluster-ready.png` |
| 6 | `task-6/screenshots/pods-running.png` |
| 7 | `task-7/screenshots/service-selfhealing.png` |
| 8 | `task-8/screenshots/probes.png` |
| 9 | `task-9/screenshots/ci-green.png` |
| 10 | `task-10/screenshots/rollout-rollback.png` |

Plus one **final screenshot** of Part A's end-to-end run (the v3 curl + self-heal
+ rollback). Save it here:

```
final-project/screenshots/end-to-end.png
```

### Quick check that everything is captured

Run this from the `devops-course/` folder — it lists every screenshots folder and
flags any that are still empty:

```bash
for d in task-*/screenshots final-project/screenshots; do
  count=$(find "$d" -type f ! -name '.gitkeep' | wc -l | tr -d ' ')
  echo "$d : $count file(s)"
done
```

✅ **Course complete when** every folder reports `1 file(s)` or more, Part A passed,
and you can answer every box in Part B.

---

## Clean up your machine

```bash
kind delete cluster --name devops-lab
docker system prune -f
```

## Where to go next (stretch goals)

1. **Ingress** — expose the app on a real hostname instead of `port-forward`.
2. **ConfigMap & Secret** — move the version string / credentials out of the image.
3. **Resource limits** — add `requests`/`limits` so one pod can't eat the node.
4. **Monitoring** — install Prometheus + Grafana and scrape a `/metrics` endpoint.
5. **Continuous Deployment** — extend the Action to `kubectl apply` after build.
6. **Helm** — template your YAML so dev/stg/prd share one chart.
