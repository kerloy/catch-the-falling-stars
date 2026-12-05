# Deployment Plan: Catch the Falling Stars as a container

The game is one static file (`index.html`), so the container is just a tiny web server that serves it. Nothing runs on the server except file serving.

## Approach

- **Image:** `nginx:alpine` with `index.html` copied in. About 50 MB, starts instantly, no build step.
- **Registry:** GitHub Container Registry (`ghcr.io/kerloy/catch-the-falling-stars`). It is free and lives next to the repo.
- **Automation:** a GitHub Actions workflow builds and pushes the image on every push to `main`, and on version tags (`m1` to `m8`).
- **Hosting:** a free or cheap container host that pulls the image (see the choice below).

## Milestones

### D1. Containerise locally
- Add `Dockerfile` (nginx:alpine, copy `index.html`, expose 80).
- Add `.dockerignore` so the docs, tags and git data stay out of the image.
- Build and run: `docker build -t catch-the-falling-stars .` then `docker run -p 8080:80 catch-the-falling-stars`.
- **Check:** `http://localhost:8080` shows the start screen, Space starts the game, and the best score still saves.

### D2. Harden the image (small, worth showing colleagues)
- Add a minimal `nginx.conf`: gzip, cache headers, a `/healthz` endpoint, and basic security headers (`X-Content-Type-Options`, `Content-Security-Policy` that allows only the inline script this game uses).
- Run as a non-root user (the `nginx-unprivileged` image on port 8080).
- **Check:** `curl -I` shows the headers, `/healthz` returns 200, and the container still plays the game.

### D3. Build and publish with GitHub Actions
- Add `.github/workflows/docker.yml`: build the image, log in to GHCR with the built-in `GITHUB_TOKEN`, push `latest` and a tag per git tag.
- **Check:** after a push to `main`, the package appears under the repo on GitHub. `docker run -p 8080:8080 ghcr.io/kerloy/catch-the-falling-stars` works from a clean machine.
- Needs the commits pushed first, and the package set to public so others can pull it.

### D4. Deploy to a host
Pick one host (decision below). The steps are the same shape: point the host at the GHCR image, expose the port, get an HTTPS URL.
- **Check:** open the public URL and play a full game.

### D5. Document
- Add a "Run with Docker" and "Deploy" section to `README.md`.
- Optional: a status badge for the workflow.

## Hosting choice

| Host | Cost | Effort | Notes |
|---|---|---|---|
| **Azure Container Apps** | Free grant covers this | Medium | Good if your team already uses Azure |
| **Google Cloud Run** | Free tier covers this | Medium | Scales to zero, HTTPS included |
| **Fly.io** | Low (small VM) | Low | Simple CLI (`fly launch`), runs the GHCR image |
| **Render** | Free web service tier | Low | Pulls a public image from GHCR, but sleeps when idle |

My recommendation: **Google Cloud Run or Fly.io** for the simplest path. Both give an HTTPS URL in a few minutes.

## Honest note
A single static file doesn't need a container. GitHub Pages or Vercel would host it for free in two minutes, with no Dockerfile. The container route is worth it if the goal is to teach containers and CI/CD. If you only want it online, Pages is the quicker answer. We can also do both.

## Prerequisites and open items
- **Docker:** the CLI is installed on this machine (29.9.2), but the Docker engine did not respond. Docker Desktop probably needs to be started before D1.
- **Push to GitHub:** 8 local commits and the tags `m2` to `m8` are not pushed yet. D3 needs them there.
- **Host account:** you need an account with whichever host you pick, and I can't sign in for you. The same applies to any billing step.
- **Public means public:** the image and the URL will be open to anyone.

## Order
D1 → D2 → D3 → D4 → D5. Each step gets its own commit and tag (`d1` to `d5`), following the same rhythm as the game milestones.
