# Task 1 — Run the app locally (no containers yet)

## Understand

Before automating anything, you must know what "working" looks like by hand.
DevOps automates a *manual* process — so first do that process manually. The
`app.py` in this folder is a tiny web server with a homepage and a `/health`
endpoint (we'll use `/health` later for Kubernetes probes).

## Solve

Copy `app.py` from this folder into a fresh working directory you'll use for the
whole course:

```bash
mkdir ~/devops-lab && cd ~/devops-lab
cp /path/to/devops-course/task-1/app.py .
```

Run it:

```bash
python3 app.py
```

## Verify

In a **second** terminal:

```bash
curl -s localhost:8080        # expect: Hello from DevOps lab v1
curl -s localhost:8080/health # expect: ok
```

✅ **Done when** both curls return the expected text. Stop the server with `Ctrl+C`.

## 📸 Screenshot

Capture your second terminal showing **both curl commands and their output**, and
save it as:

```
task-1/screenshots/curl-output.png
```
