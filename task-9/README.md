# Task 9 — Automate build & push with CI (GitHub Actions)

## Understand

CI (Continuous Integration) means: every push **automatically** builds and
validates your code — no human running commands. This replaces the manual steps
you did in Tasks 3–4 and is the heart of DevOps. GitHub Actions runs the pipeline
for you on every push to `main`.

## Solve

Copy `ci.yaml` from this folder into `.github/workflows/` in your repo:

```bash
cd ~/devops-lab
mkdir -p .github/workflows
cp /path/to/devops-course/task-9/ci.yaml .github/workflows/ci.yaml
git add .github && git commit -m "Task 9: CI pipeline" && git push
```

> No secrets to configure — the workflow uses the built-in `GITHUB_TOKEN`.

## Verify

Open GitHub → your repo → the **Actions** tab.

- Expect: a workflow run triggered by your push, finishing with a green ✅.
- Expect: a new image tagged with the commit SHA under **Packages**.

✅ **Done when** the Actions run is green and produced an image you *never built by hand*.

## 📸 Screenshot

Capture the **Actions tab showing the green ✅ workflow run** (job steps expanded
is even better). Save as:

```
task-9/screenshots/ci-green.png
```
