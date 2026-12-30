import os, subprocess, sys
from containedin import Environment

pr = os.environ["PR_NUMBER"]

# The pull request's checkout as one archive (tracked files at HEAD).
subprocess.run(["git", "archive", "--format=tar.gz", "-o", "/tmp/src.tgz", "HEAD"], check=True)

# It sleeps 5 minutes after the last request and the next visit wakes it.
# It's deleted when the pull request closes, or after 7 days with no visits.
env = Environment.create(shape="medium", name=f"pr-{pr}", idle_pause="http")
with open("/tmp/src.tgz", "rb") as f:
    env.write("/work/src.tgz", f.read())

r = env.run("mkdir -p /work/src && tar -xzf /work/src.tgz -C /work/src && "
            "cd /work/src && npm ci && npm run build && npm test",   # your build and tests
            timeout_seconds=1800)
print(r.stdout)
print(r.stderr, file=sys.stderr)
if r.exit_code != 0:
    env.destroy()
    sys.exit(r.exit_code)

# Start the app in the background; it must listen on 0.0.0.0.
env.run("cd /work/src && (setsid npm start >/tmp/app.log 2>&1 &)")
url = env.public_url(3000)
print("preview:", url)
if "GITHUB_OUTPUT" in os.environ:
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"url={url}\n")
