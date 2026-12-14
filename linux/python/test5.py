import platform
import os

print(f"OS : {platform.system()}{platform.release()}")

print(f"Machine : {platform.machine()}")

print(f"number of cpus : {os.cpu_count()}")

print(f"current working Directory : {os.getcwd()}")
