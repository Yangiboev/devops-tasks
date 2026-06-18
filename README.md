# DevOps Beginner Course — Ship an App from Laptop to Cloud

**One project, ten tasks, in ten folders.** You take a tiny web app and carry it
the whole way a real team would: run it locally → containerize it → automate the
build → deploy to Kubernetes → add CI/CD, health checks, and rollback. Each task
builds on the previous one, so by the end you have a complete pipeline you
understood every step of.

## How to use this course

1. Do the tasks **in order**, `task-1` → `task-10`.
2. Open each folder's `README.md` and follow it top to bottom.
3. Every task has the same shape:
   - **Understand** — what the piece is and *why* it exists.
   - **Solve** — exact commands/files to make it work.
   - **Verify** — a concrete check with expected output.
   - **📸 Screenshot** — capture proof and save it in that task's `screenshots/` folder.
4. When all 10 are done, go to **`final-project/`** to self-verify and submit your screenshots.

## Folder map

| Folder | Task | Core concept |
|---|---|---|
| `task-1` | Run app locally | manual baseline |
| `task-2` | Git + GitHub | version control = source of truth |
| `task-3` | Dockerfile | containerization |
| `task-4` | Push to registry | image registries |
| `task-5` | Create kind cluster | local Kubernetes |
| `task-6` | Deployment YAML | declarative infra |
| `task-7` | Service + access | networking + self-healing |
| `task-8` | Health probes | liveness / readiness |
| `task-9` | GitHub Actions | CI automation |
| `task-10` | Rollout & rollback | zero-downtime deploys |
| `final-project` | Verify everything | submit screenshot proof |

## Prerequisites

| Tool | Install check |
|---|---|
| Git | `git --version` |
| Docker Desktop | `docker --version` |
| kubectl | `kubectl version --client` |
| kind | `kind --version` |
| A GitHub account | log in at github.com |

> macOS: `brew install git kubectl kind` + install Docker Desktop from docker.com.
> If any check errors, fix that first.

## A note on the screenshots

The screenshots are not busywork — they are your **evidence**. In real DevOps you
prove a deploy worked with logs, dashboards, and green pipelines, not by saying
"trust me." Each task tells you exactly what to capture. Name files clearly, e.g.
`task-1/screenshots/curl-output.png`.

Start with **`task-1/README.md`**.
