import os
import subprocess

def run(cmd, cwd=None):
    print(f"$ {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd)

s2 = os.path.expanduser("~/os-lab/s2")
os.makedirs(s2, exist_ok=True)

# Inspect and modify permissions
for cmd in [
    'printf "Permission demo\\n" > access.txt',
    "ls -l access.txt",
    "chmod u=rw,g=r,o= access.txt",
    "ls -l access.txt",
    "chmod 640 access.txt",
    "ls -l access.txt",
    "chmod u+x access.txt",
    "chmod go-w access.txt",
    "chmod 600 access.txt",
    "ls -l access.txt",
]:
    run(cmd, cwd=s2)

# Ownership (chown)
for cmd in [
    "id",
    'chown "$(id -un):$(id -gn)" access.txt',
    "ls -l access.txt",
]:
    run(cmd, cwd=s2)

# umask default permissions
for cmd in [
    "(umask 022; mkdir -p mask022; touch mask022/new.txt; ls -ld mask022; ls -l mask022/new.txt)",
    "(umask 077; mkdir -p mask077; touch mask077/new.txt; ls -ld mask077; ls -l mask077/new.txt)",
]:
    run(cmd, cwd=s2)
    