import subprocess
args=["uv", "run", "chainlit", "run", "src/Frontand/app.py", "-w"]
subprocess.run(
    args=args
).returncode