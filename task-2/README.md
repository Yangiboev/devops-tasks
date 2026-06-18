# Task 2 — Put it under version control

## Understand

Git is the source of truth in DevOps. Pipelines trigger on commits; deployments
map to commits. Nothing gets automated until it's tracked. GitHub is where your
repo lives so a CI server (Task 9) can reach it.

## Solve

From your `~/devops-lab` working directory:

```bash
git init
printf "__pycache__/\n*.pyc\n" > .gitignore
git add .
git commit -m "Task 1: minimal web app"
```

Create a new **empty** repo on GitHub named `devops-lab` (no README), then:

```bash
git remote add origin https://github.com/<your-username>/devops-lab.git
git branch -M main
git push -u origin main
```

## Verify

```bash
git log --oneline   # expect: your commit listed
git remote -v       # expect: origin pointing at your GitHub repo
```

Refresh the GitHub repo page — `app.py` and `.gitignore` should be there.

✅ **Done when** your code is visible on GitHub and `git log` shows your commit.

## 📸 Screenshot

Capture the **GitHub repo page in your browser** showing your files and commit
message. Save as:

```
task-2/screenshots/github-repo.png
```
