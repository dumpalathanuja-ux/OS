import os
import shutil
import subprocess

def run(cmd, cwd=None):
    print(f"$ {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd)

# Part 1: Process snapshot
run("ps")
run("ps -f")

# Part 2: Automatic .txt file backup (Python version of backup.sh)
script_lab = os.path.expanduser("~/os-lab/s2/script-lab")
backup_dir = os.path.join(script_lab, "backup")
os.makedirs(backup_dir, exist_ok=True)

# Create sample files
for name in ("a.txt", "b.txt"):
    open(os.path.join(script_lab, name), "a").close()

def backup_txt():
    count = 0
    for name in sorted(os.listdir(script_lab)):
        src = os.path.join(script_lab, name)
        dst = os.path.join(backup_dir, name)
        if name.endswith(".txt") and os.path.isfile(src):
            if os.path.exists(dst):
                print(f"Skipped: {name} (exists)")
            else:
                shutil.copy2(src, dst)
                print(f"Copied: {name}")
                count += 1
    print(f"Files copied: {count}")

print("\n--- First run ---")
backup_txt()
print("\n--- Second run ---")
backup_txt()