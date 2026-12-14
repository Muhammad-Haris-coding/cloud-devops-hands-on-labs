import subprocess
import os

bash_script= """#!/bin/bash
echo "Generating script running..."
echo "Current Date : $(date)"
echo "Disk usage : "
df -h / | tail -1
"""

script_path= "/tmp/generated_script.sh"
with open(script_path, "w") as f:
	f.write(bash_script)

os.chmod(script_path, 0o755)
result=subprocess.run([script_path] , capture_output=True , text=True)
print(result.stdout)
