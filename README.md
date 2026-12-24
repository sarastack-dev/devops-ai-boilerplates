# DevOps & AI Boilerplates

Production-ready, containerized templates for rapid VPS deployments, AI API wrappers, and automated Python workflows.

## Templates

| Template | Stack | Use Case |
| :--- | :--- | :--- |
| [`01-n8n-traefik-ssl`](./01-n8n-traefik-ssl) | n8n, PostgreSQL 16, Traefik v3, Let's Encrypt | Self-hosted workflow automation over HTTPS with isolated DB network |
| [`02-colab-to-fastapi-docker`](./02-colab-to-fastapi-docker) | FastAPI, Uvicorn, Pydantic, Docker | Wrap a Colab notebook or Python AI model as a containerized REST API |

## Approach
- **Fast delivery:** Clean Docker Compose setups structured for quick local validation and VPS handoff.
- **Security baseline:** Isolated networks, non-root containers, environment-based secrets, and automated SSL where applicable.
