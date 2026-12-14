# Docker Hands-On Labs

These exercises use small workloads to isolate Docker behaviors: service discovery, bind mounts, named-volume persistence, and replicated services. The repository combines preserved training source with labeled reconstructions of exercises recovered from the VM.

**Learning objectives** include reading Compose and Swarm state, following data across container restarts, distinguishing bind mounts from named volumes, and documenting runtime work when a source tree was never saved.

## Architecture and stack

```mermaid
flowchart LR
    Browser["Browser on localhost"] --> Web["Flask web container"]
    Web --> Redis["Redis service"]
    Browser --> Nginx["Nginx static-site container"]
    Nginx --> Bind["Read-only HTML bind mount"]
    Fixture["Ubuntu volume exercise"] --> Data["Named volume"]
    Manager["Local Swarm manager"] --> Replicas["Two Nginx task replicas"]
```

The labs use Docker Engine, Compose, Docker Swarm, Python, Flask, Redis, Nginx, Ubuntu, and OpenSSH.

| Path | Role |
|---|---|
| `compose/flask-redis` | Original Flask/Redis counter, with a local-only web port |
| `fundamentals/nginx-static-site` | Original CV layout adapted to synthetic content and a new Compose file |
| `runtime/README.md` | Reconstructed Swarm, persistence, SSH, and Node training notes |

## Setup and configuration

Run the exercises on a disposable local Docker Engine with Compose v2 or later. Builds and image pulls may require registry access. The counter expects a Redis service on its Compose network. Override `APP_PORT`, `REDIS_HOST`, or `REDIS_PORT` in its local `.env` if needed. The statically served HTML uses host port `8088` and a read-only bind mount. Both web ports listen on loopback.

```bash
cd compose/flask-redis
install -m 600 .env.example .env
docker compose config --quiet
docker compose up -d --build
curl --fail --silent http://127.0.0.1:8083/
curl --fail --silent http://127.0.0.1:8083/
docker compose ps
docker compose down

cd ../../fundamentals/nginx-static-site
docker compose config --quiet
docker compose up -d
curl --fail --silent http://127.0.0.1:8088/
docker compose down
```

Two counter requests should show increasing totals. The counter does not declare a Redis data volume. The Swarm and named-volume runbook lists intended commands for a separate training engine.

## Verified evidence

| Original VM result | Scope |
|---|---|
| `swarm-test` showed **2 desired and 2 running tasks** on a single manager | Nginx published port `8080` to container port `80`; no HTTP test was recorded |
| `demo_data` held `/data/first.txt`, a **15-byte** artifact | It remained available through the Docker API after its container stopped |
| `ssh-client` and `ssh-server` shared `ssh-network` | Recovered configuration and command categories confirm setup and connection attempts; no successful authentication was independently verified |
| The Compose counter had stopped Flask and Redis containers | The container’s app file matched the archived original byte for byte |
| The stopped Nginx CV container used a read-only bind mount | The publication page is synthetic and its new Compose file was checked statically |
| The stopped Node container used `simple-node-app:1.0` | The container source matched the downloaded archive; publication excludes that code |

## Troubleshooting, security, and cleanup

If the counter cannot reach Redis, check the Compose service status and service name. If a port is occupied, change the counter port in `.env` or adjust the static site’s loopback mapping. Do not copy original CV contact details, SSH keys, histories, or container filesystem layers into a public repository. Use `docker compose down` from each Compose lab. Follow the dedicated exercise cleanup in the runbook for individually created containers, services, or volumes.

The exercises show which state survives a stopped container and which evidence supports a claim about orchestration versus application behavior.
