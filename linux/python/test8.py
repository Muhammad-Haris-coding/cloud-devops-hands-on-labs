import os 
import subprocess

folder= "../new_folder"
os.makedirs(folder, exist_ok=True)

for filename in os.listdir(folder):
	filepath=os.path.join(folder,filename)
	if os.path.isfile(filepath):
		result=subprocess.run(["du", "-h", filepath], capture_output=True, text=True)
		size_info= result.stdout.split()[0] if result.stdout else "N/A"
		print(f"{filename}:{size_info}")
