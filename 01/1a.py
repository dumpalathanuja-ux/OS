import os
import subprocess

def run(cmd, cwd=None):
    print(f"$ {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd)

s1 = os.path.expanduser("~/os-lab/s1")
os.makedirs(s1, exist_ok=True)

# Basic checks
for cmd in ["whoami", "pwd", "bash --version", "python3 --version"]:
    run(cmd)

# Navigation & directory creation
run("mkdir -p notes backup", cwd=s1)
run("pwd", cwd=os.path.join(s1, "notes"))
run("ls", cwd=s1)

# Create, copy, move, and delete files
run('printf "Linux\\nShell\\nOS\\n" > notes/a.txt', cwd=s1)
run("cp notes/a.txt backup/a.txt", cwd=s1)
run("mv notes/a.txt notes/report.txt", cwd=s1)
run("ls -l notes backup", cwd=s1)
run("mkdir -p empty && rmdir empty", cwd=s1)
run("rm -f backup/a.txt", cwd=s1)  # non-interactive remove for script

# Read file contents
for cmd in [
    "cat notes/report.txt",
    "head -n 2 notes/report.txt",
    "tail -n 1 notes/report.txt",
]:
    run(cmd, cwd=s1)