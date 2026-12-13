# CI/CD Pipeline: GitHub Actions, Docker, AWS EC2

A Python web app that is tested, containerised and deployed automatically on every push to `main`.

## Pipeline flow
test (pytest) → build (Docker) → push (Docker Hub) → deploy (EC2 over SSH)

## Tools
Python, pytest, Docker, Docker Hub, GitHub Actions, AWS EC2

## Secrets used
DOCKERHUB_USERNAME, DOCKERHUB_TOKEN, EC2_HOST, EC2_SSH_KEY

## What I learned
- Stopping later stages when tests fail, using `needs`
- Keeping credentials out of code with GitHub Secrets
- Fixing a failed Docker Hub login caused by missing secrets
