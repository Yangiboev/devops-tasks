# Task 3 — Containerize the app with Docker

## Understand

A container packages your app *plus* its runtime so it runs the same on any
machine. This kills "works on my machine" and is the exact unit Kubernetes will
schedule later. The `Dockerfile` in this folder is the recipe for that package.

## Solve

Copy the `Dockerfile` from this folder into `~/devops-lab`, then build and run:

```bash
cd ~/devops-lab
cp /path/to/devops-course/task-3/Dockerfile .

docker build -t devops-lab:v1 .
docker run -d -p 8080:8080 --name lab devops-lab:v1
```

> Stop any leftover `python app.py` from Task 1 first, so you know the *container*
> is what's answering.

## Verify

```bash
docker ps              # expect: container "lab", STATUS = Up
curl -s localhost:8080 # expect: Hello from DevOps lab v1
```

✅ **Done when** the curl works and `docker ps` shows the running container.

Clean up and commit:

```bash
docker rm -f lab
git add Dockerfile && git commit -m "Task 3: containerize" && git push
```

## 📸 Screenshot

Capture one terminal showing **`docker ps` output and the successful `curl`** in
the same view. Save as:

```
task-3/screenshots/docker-run.png
```
