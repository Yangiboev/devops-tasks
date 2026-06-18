# Task 4 — Push the image to a registry

## Understand

Your laptop can't be the source of images for a cluster. A *registry* is a shared
store for container images; the cluster pulls from there. We use GitHub Container
Registry (GHCR) — free and tied to your account.

## Solve

Create a GitHub **Personal Access Token (classic)** with the `write:packages`
scope. Then log in and push:

```bash
export CR_PAT=<your-token>
echo $CR_PAT | docker login ghcr.io -u <your-username> --password-stdin

docker tag devops-lab:v1 ghcr.io/<your-username>/devops-lab:v1
docker push ghcr.io/<your-username>/devops-lab:v1
```

## Verify

Prove the image truly lives in the cloud by deleting your local copy and pulling
it back:

```bash
docker rmi ghcr.io/<your-username>/devops-lab:v1
docker pull ghcr.io/<your-username>/devops-lab:v1
# expect: "Status: Downloaded newer image for ghcr.io/.../devops-lab:v1"
```

✅ **Done when** the pull succeeds *after* deleting the local image. On GitHub the
package shows under your profile → **Packages**.

## 📸 Screenshot

Capture **either**: the terminal showing `docker push` succeeding, **or** the
GHCR package page in your browser. Save as:

```
task-4/screenshots/registry-push.png
```
