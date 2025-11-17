import subprocess

args=["uv","run","chainlit","run","src/Frontend/app.py","-w"]
subprocess.run(
    args=args
).returncode