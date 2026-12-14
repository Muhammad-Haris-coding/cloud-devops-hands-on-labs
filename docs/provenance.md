# Provenance and change record

The collection is based on training files and runtime evidence from one Ubuntu VM. No prior Git history was recovered for this training work. The initial publication commit, when created, will record the consolidation at its actual date.

| Area | Source and changes |
|---|---|
| [Linux](../linux/README.md) | Preserved Bash and Python exercises. Adapted one HTTP example to require an explicit destination and one systemd example to query unit state without changing it. |
| [Docker](../docker/README.md) | Preserved the Flask and Redis exercise. Adapted the original static CV layout to synthetic content. Created a new local-only Nginx Compose example. The SSH, Swarm, persistence, and Node exercise notes are reconstructions from runtime evidence. |
| [Employee App](../docker/compose/employee-app/README.md) | Preserved app and schema logic. Parameterized configuration, added same-origin Nginx proxying and loopback binding, and rendered employee fields as text in the browser. |
| [Health Monitor](../docker/compose/health-monitor/README.md) | Preserved the collector and service topology. Parameterized credentials, bound Grafana to loopback, and documented the distinction between observed runtime and untested dashboard setup. |
| [K3s](../kubernetes/README.md) | Preserved seven training labs. Substituted example Ingress hosts, removed an identifying annotation, and supplied a blank Secret template and presence-only check. |
| [Jenkins](../jenkins/README.md) | Wrote a new local-only Compose setup from evidence of the original controller. The reconstruction does not include a build job or existing controller credentials. |

The main README, diagrams, runbooks, and evidence summaries are AI-assisted documentation. Runtime evidence reflects inspection of the original VM. The verification attached to this consolidation is limited to safe local static validation.

The downloaded Node example included a license reference, but its rights holder and redistribution permission could not be verified. Its code, archive, and bundled README are excluded. The public-use decision for the authored source belongs to its owner. No repository-wide license has been inferred.
