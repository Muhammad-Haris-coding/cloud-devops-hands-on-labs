# Employee App on Docker Compose

This training application stores sample employee records behind a Flask API and serves a browser interface through Nginx. It addresses three practical problems in a multi-service stack: keeping the database private, waiting for dependencies to become ready, and giving the browser a single origin.

**Learning objectives** include building a Python service image, routing HTTP through Nginx, checking service health, and preserving PostgreSQL data independently of a container.

## Architecture and stack

```mermaid
flowchart LR
    Browser["Browser on localhost"] --> Nginx["Nginx frontend and reverse proxy"]
    Nginx --> Flask["Flask API"]
    Flask --> PG["PostgreSQL 16"]
    PG --> Volume["Named volume"]
```

Nginx serves the HTML and proxies `/employees` to Flask over the Compose network. Flask uses `psycopg2-binary`, initializes the `employees` table, and implements list and create operations. The database and the API have health checks. PostgreSQL and Flask have no published host ports in the publication configuration.

| Path | Role |
|---|---|
| `compose.yaml` | Service dependencies, network, and persistent volume |
| `frontend/index.html` and `frontend/default.conf` | Browser interface and same-origin proxy |
| `backend/` | Flask source, dependencies, and Dockerfile |
| `.env.example` | Configuration keys with an empty password |

## Run and configure

Use Docker Engine and Docker Compose v2 or later in a disposable local environment. Building the image may require registry and package access. Copy the example file and set a unique `DB_PASSWORD` in a local editor. `DB_NAME` and `DB_USER` must match the PostgreSQL database and role. `WEB_PORT` defaults to `8082`.

```bash
install -m 600 .env.example .env
docker compose config --quiet
docker compose up -d --build
docker compose ps
curl --fail --silent http://127.0.0.1:8082/employees
```

Open `http://127.0.0.1:8082` and add a synthetic employee to check the browser, API, and database path. For example, use a fictitious name and an address under `example.test`. On a new volume an empty array is the expected API response before the first entry.

## Verification and troubleshooting

The original VM retained the frontend, backend, and PostgreSQL containers plus the database volume. All three containers were stopped during the runtime audit. The backend app file in the container matched the archived original. The publication configuration was validated statically. The reverse proxy and employee creation flow still need a runtime test.

A `502` usually means the proxy cannot reach the Flask service. Check `docker compose ps` and the backend health status. If a reused PostgreSQL volume rejects a new password, changing `.env` alone does not change a role already initialized in PostgreSQL. The app is a local demonstration with no application login. Employee records are treated as text in the browser. Use synthetic data and keep `.env` and database exports private.

## Cleanup and learning outcomes

Run `docker compose down` when finished. This retains the database volume. Review the backup and retention decision before removing it. The lab demonstrates the difference between container lifecycle and database persistence, and how a single-origin proxy removes the need for broad browser CORS settings.
