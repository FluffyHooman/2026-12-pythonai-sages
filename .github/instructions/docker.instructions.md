---
applyTo: "**/Dockerfile"
---

# Docker Instructions

These rules guide Dockerfile authoring for reproducible, testable builds of the exercise.

## Base images

- Use official Python images with explicit tags (e.g., `python:3.14-slim`). Do NOT use ambiguous `latest` tags.
- For multi-stage builds, use the same base image for builder and runtime stages to avoid OS/library mismatches.

## Multi-stage builds and entrypoints

- Detailed multi-stage build and build-time script guidance has been moved to `.github/skills/build.skill.md` (builder-stage testing, artifact locations, and script usage).
- In short: prefer repository helper scripts (eg. `bin/test-unittest`, `bin/run-app`) and ensure build stages run tests and only copy necessary runtime artifacts into the final image.

## Image tagging and versioning

- Use explicit tags for releases (e.g., `v0.1.0`). Use `:latest` only for a deliberately chosen CI artifact, not for dev builds.

## Size and reproducibility

- Keep images minimal but avoid mixing libc families between builder and runtime (e.g., do not have builder use glibc image while runtime uses musl-based Alpine).
- Do not copy `.venv` or development artifacts into images.
