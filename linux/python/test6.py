import subprocess

result= subprocess.run(["ls","-la"], capture_output=True, text=True)
print("STDOUT :")
print(result.stdout)
if result.returncode != 0:
	print("Error :",result.stderr)
