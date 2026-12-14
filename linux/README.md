# Linux Automation Labs

These Bash and Python exercises practice turning simple Linux inspection tasks into repeatable scripts. The work covers prompts and loops, machine metadata, disk reporting, and running a system command from Python.

**Learning objectives** include recognizing input and exit-status boundaries, using the Python standard library to collect system facts, and querying a service without managing it.

## Architecture and stack

```mermaid
flowchart LR
    Input["Operator input"] --> Bash["Bash exercises"]
    Bash --> Output["Terminal result"]
    Python["Python 3 exercises"] --> Linux["OS metadata and Linux tools"]
    Linux --> Output
```

| Path | Role |
|---|---|
| `bash/test.sh`, `test1.sh`, `test2.sh` | Original input and control-flow exercises |
| `bash/test4.sh` | Adapted HTTP command exercise; no request without an explicit URL |
| `python/test5.py` through `test8.py` | Original platform, directory, disk, and subprocess exercises |
| `python/test9.py` | Publication adaptation that queries a systemd unit read-only |

## Run and configure

Use Bash, Python 3, and the relevant local Linux utilities. Most scripts take the working directory or command input directly. Run from a directory you own and want to inspect. `test4.sh` prints usage without an argument. Use a local, authorized lab URL only if you intend to make an HTTP request. The systemd example needs a running systemd environment and takes a unit name as its only argument.

```bash
bash bash/test.sh
bash bash/test2.sh
bash bash/test4.sh
python3 python/test5.py
python3 python/test9.py systemd-journald.service
```

System output varies by machine. Use a disposable working directory for `test7.py` and `test8.py`. The original exercises include creating a file, changing its mode, and creating a directory. Review the target paths in the scripts before running them.

## Verification and troubleshooting

All four archived Bash files parsed with `bash -n` and all five original Python scripts parsed during the original audit. The publication scripts also passed syntax checks. The edited standalone scripts were inspected locally. Output from commands that depend on a particular machine or unit is environment-specific.

If a system command is unavailable, check the script for the utility it invokes and use the intended Linux environment. A missing systemd bus can be expected in a container or sandbox. Keep local paths, usernames, and terminal output out of public examples.

## Cleanup and learning outcomes

No persistent services, containers, or volumes are required. Remove only disposable files and directories created in your scratch workspace. The exercises demonstrate basic scripting and the difference between querying a service and changing its state.
