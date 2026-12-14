# Reconstructed Docker runtime exercises

These recipes were written from Phase 2 evidence. They are new runbooks and were reviewed statically. Run only on a disposable local Docker engine with the named images already present or with permission to pull them. Availability of a management endpoint does not establish application reachability.

## Swarm replication

Check `docker info --format '{{.Swarm.LocalNodeState}}'` on your exercise engine. If this is a new dedicated engine and you explicitly intend to initialize a Swarm, use `docker swarm init` there. This changes the engine’s mode. The following service uses an alternate demo name and no published port so it does not expose the routing mesh.

```bash
docker service create --name portfolio-swarm-web --replicas 2 nginx:alpine
docker service ls --filter name=portfolio-swarm-web
docker service ps portfolio-swarm-web
docker service rm portfolio-swarm-web
```

Expect two running tasks on a healthy single-node manager. On the original VM, `swarm-test` was already running with two replicas and a published port, and the engine reported no Swarm Config objects. Do not leave or reconfigure the original Swarm as part of this exercise.

## Named-volume persistence

Substitute a new name if the volume already exists. The first container writes only a synthetic fixture. The second mounts the same volume read-only and verifies the expected text without displaying it.

```bash
docker volume create portfolio-volume-demo
docker run --rm --mount type=volume,src=portfolio-volume-demo,dst=/data   ubuntu:latest sh -ec 'printf "%s\n" "portfolio persistence" > /data/proof.txt'
docker run --rm --mount type=volume,src=portfolio-volume-demo,dst=/data,readonly   ubuntu:latest grep -qx 'portfolio persistence' /data/proof.txt
```

A zero exit status is the expected result for the new fixture. Leave the named volume in place until you decide it is disposable. The observed VM evidence was a different file, `demo_data:/data/first.txt`, and no content from that file is reproduced.

## OpenSSH client and server

The historical containers were Ubuntu with OpenSSH, separated from other workloads by `ssh-network`. The server configuration and shell-history categories indicate setup and client connection attempts. A successful authentication result and effective server settings were unavailable. A safe metadata check for those retained containers is:

```bash
docker container ls -a --filter name=ssh-client --filter name=ssh-server
docker network inspect --format '{{.Driver}}' ssh-network
```

The recovered server’s main configuration enabled password authentication. Treat that as historical evidence. For a fresh lab use disposable, non-root accounts and dedicated keys, and keep the SSH service off host-published ports. Stop and remove only resources from that fresh lab after verification.

## Downloaded Node Docker sample

The private archive contains the original ZIP and extracted eight-file sample. It demonstrated packaging a dependency-free Node HTTP service with a health endpoint and a non-root container user. A Docker build tag and matching container copy corroborate use in training. The package and README refer to MIT, but the audit could not verify an identifiable rights holder or a complete redistribution grant. The source, README, and ZIP therefore stay in private preservation.
