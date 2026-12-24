# DevOps & AI Boilerplates

Production-ready, containerized templates for rapid VPS deployments, AI API wrappers, and automated Python workflows.

## Templates

| Template | Stack | Use Case |
| :--- | :--- | :--- |
| [`01-n8n-traefik-ssl`](./01-n8n-traefik-ssl) | n8n, PostgreSQL 16, Traefik v3, Let's Encrypt | Self-hosted workflow automation over HTTPS with isolated DB network |

## Quick Approach
- **Zero-friction delivery:** Clean Docker Compose setups tested locally before deployment.
- **Security first:** Databases isolated on internal Docker networks, environment-based secrets, and automated SSL via Traefik.
