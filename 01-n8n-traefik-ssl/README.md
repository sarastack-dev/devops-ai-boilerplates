# Self-Hosted n8n with Traefik v3, Automatic SSL & PostgreSQL

Deploy a self-hosted **n8n** instance behind **Traefik v3** with automatic Let's Encrypt HTTPS certificates and an isolated **PostgreSQL 16** backend.

## Architecture Highlights
- **Network Isolation:** PostgreSQL runs solely on an `internal` Docker network and is never exposed directly to the public internet or reverse proxy.
- **Automatic HTTPS:** HTTP (`:80`) automatically redirects to HTTPS (`:443`) using Let's Encrypt HTTP-01 challenge.
- **Reliable Startup:** n8n waits for PostgreSQL's `pg_isready` health check before booting.
- **Execution Pruning:** Automatically cleans execution logs older than 7 days (`168h`) to prevent disk exhaustion on small VPS plans.

## Prerequisites
- A Linux VPS with Docker & Docker Compose v2 installed.
- Ports `80` and `443` open in your firewall / security group.
- A DNS `A` record pointing `n8n.example.com` to your server's public IP.

## Quick Start

1. Copy the environment template and fill in your values:
   ```bash
   cp .env.example .env
   openssl rand -hex 32   # paste into N8N_ENCRYPTION_KEY
   ```

2. Validate and launch:
   ```bash
   docker compose config
   docker compose up -d
   ```

3. Check logs and status:
   ```bash
   docker compose ps
   docker compose logs -f traefik n8n
   ```

## Backup Note
Always back up your `N8N_ENCRYPTION_KEY` alongside the PostgreSQL dump:
```bash
docker exec n8n-postgres pg_dump -U n8n_user n8n > n8n_backup.sql
```
