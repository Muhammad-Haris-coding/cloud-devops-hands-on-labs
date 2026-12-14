# Health Monitoring on Docker Compose

This lab records periodic CPU, memory, disk, and uptime samples in PostgreSQL. Grafana is available as a local visualization service. The project addresses how to keep a lightweight collector independent of the datastore and visualization layer.

**Learning objectives** include collecting metrics with `psutil`, retrying database initialization, keeping database data and UI state in separate volumes, and verifying data persistence through SQL.

## Architecture and stack

```mermaid
flowchart LR
    Sample["Metrics visible to the collector"] --> Collector["Python and psutil collector"]
    Collector --> PG["PostgreSQL 16"]
    PG --> DBVol["PostgreSQL volume"]
    Browser["Browser on localhost"] --> Grafana["Grafana"]
    Grafana -. "Optional PostgreSQL data source" .-> PG
    Grafana --> GrafVol["Grafana volume"]
```

| Path | Role |
|---|---|
| `collector/health_check.py` | Samples and stores metrics about every 30 seconds |
| `collector/Dockerfile` and `collector/requirements.txt` | Python image, `psutil`, and PostgreSQL driver |
| `compose.yaml` | Collector, PostgreSQL, Grafana, network, and named volumes |
| `.env.example` | Database, Grafana administrator, image, and port settings |

Metric scope depends on namespaces, cgroups, and the collector container’s filesystem. A sample from this lab does not establish VM-wide monitoring. Grafana can connect to PostgreSQL over the Compose network if a data source is configured manually. No data source or dashboard is provisioned by the repository.

## Run and configure

Use Docker Engine and Docker Compose v2 or later. Copy the example file and set unique values for `DB_PASSWORD` and `GRAFANA_ADMIN_PASSWORD` without sharing them. `GRAFANA_PORT` defaults to `3000`. `GRAFANA_IMAGE` can be set to a reviewed tag or digest for repeatability.

```bash
install -m 600 .env.example .env
docker compose config --quiet
docker compose up -d --build
docker compose ps
docker compose exec -T db sh -ec   'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Atc "SELECT count(*) FROM health_metrics;"'
```

Repeat the query after at least one sampling interval. A rising count is the expected result. To explore visualization, open `http://127.0.0.1:3000` and configure a PostgreSQL data source using the service name `db`. Use a separate read-only database role for dashboard queries.

## Verification and troubleshooting

The original collector, database, and Grafana containers were running during the runtime audit, and PostgreSQL reported healthy. The collector source matched the container copy. The inspected Grafana database contained zero dashboards and zero data sources. The publication configuration passed static checks. Sample insertion and Grafana login on this configuration still need a runtime test.

If the table is missing, wait for database initialization and inspect collector status. If the count stops increasing, check database credentials and collector access to the metric sources. A fresh Grafana volume is expected to have no charts. Keep real monitoring data, database contents, and the Grafana administrator password private. Only the Grafana port is published, on loopback.

## Cleanup and learning outcomes

Run `docker compose down` to stop the lab while keeping both volumes. The lab shows how to verify a telemetry path independently of dashboard availability and how container context affects the meaning of collected metrics.
