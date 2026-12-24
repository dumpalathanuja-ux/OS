import os
import subprocess

def run(cmd, cwd=None):
    print(f"$ {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd)

s1 = os.path.expanduser("~/os-lab/s1")
os.makedirs(s1, exist_ok=True)

# Everyday commands
for cmd in [
    "date",
    "cal || echo 'cal not installed'",
    "who",
    "whoami",
    'echo "Hello OS"',
    "wc -l notes/report.txt",
    "sort notes/report.txt",
    "grep -n Shell notes/report.txt",
    'find . -name "*.txt"',
]:
    run(cmd, cwd=s1)

# Redirection and pipes
for cmd in [
    "date > log.txt",
    'echo "Session 1 Completed" >> log.txt',
    "cat log.txt",
    "wc -l < log.txt",
    "grep -n Shell notes/report.txt | wc -l",
    "ls missing-file.txt 2> error.txt",
    "cat error.txt",
]:
    run(cmd, cwd=s1)