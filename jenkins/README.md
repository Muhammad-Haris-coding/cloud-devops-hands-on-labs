# Jenkins Controller Setup in Docker

This repository documents a recovered Jenkins controller setup. It addresses controller persistence and safe local access before jobs or build agents are configured. The Compose file is a new reconstruction and uses a fresh named volume.

**Learning objectives** include understanding `JENKINS_HOME`, separating controller state from source control, mapping a local UI port, and inspecting controller metadata without reading credentials.

## Architecture and stack

```mermaid
flowchart LR
    Browser["Local browser"] --> Web["127.0.0.1:8081"]
    Web --> Jenkins["Jenkins LTS controller on JDK 21"]
    Jenkins --> Home["Named JENKINS_HOME volume"]
```

| Path | Role |
|---|---|
| `compose.yaml` | Jenkins LTS image, loopback UI, and dedicated data volume |
| `.env.example` | Optional controller image and UI port settings |

The reconstruction does not mount the Docker socket or certificate volume and does not publish an inbound agent port. Those are separate design choices that require a reviewed build-agent setup.

## Setup and execution

Use Docker Engine and Docker Compose v2 or later. Build this as a separate lab project, with a new volume, on a port that is free. Use a different `JENKINS_PORT` if the original controller is still on `8081`. The default image tag is `jenkins/jenkins:lts-jdk21`. Use a reviewed pinned tag or digest if repeatability is required.

```bash
install -m 600 .env.example .env
docker compose config --quiet
docker compose up -d
docker compose ps
```

Open `http://127.0.0.1:8081` if using the default port. Complete the setup wizard using the instance’s private administrator setup procedure. Do not expose setup credentials in recorded terminals, documentation, or logs. Plugin installation can require external network access and is a separate step.

## Verified evidence and troubleshooting

| Original VM evidence | Finding |
|---|---|
| Controller | Jenkins **2.580.3**, security enabled, two configured executors |
| Runtime | The container was running from `jenkins/jenkins:lts-jdk21` and mapped `jenkins-data` to `/var/jenkins_home` |
| Jobs and SCM | Zero job configs and builds; no workspace, job SCM settings, archived artifacts, or Jenkinsfile recovered |
| Publication reconstruction | Compose configuration checked statically; the new controller and setup wizard were not started |

If the UI is unreachable, check Compose status, the selected local port, and controller startup time. Check your chosen volume if a fresh setup wizard appears unexpectedly. Avoid copying users, plugins with private configuration, credentials, or `secrets/` from an old installation into a public repository.

## Cleanup and learning outcomes

Run `docker compose down` to stop the reconstruction and retain its named volume. Keep the original controller and its volume separate. The exercise shows which files and state support a claim of controller setup and why job definitions and build records are needed to claim pipeline execution.
