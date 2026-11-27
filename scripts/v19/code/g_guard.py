# A process-level guard for model-written code: allow-listed env, own process group, rlimits, timeout, capped output.
# It is a GUARD, not isolation: it cannot stop file reads under your user or network use. Use a container or VM for that.
import os, resource, signal, subprocess, sys, tempfile, time

def run(code, cpu=(None, None), timeout=5.0, cap=200):
    work = tempfile.mkdtemp(prefix="guard-")
    env = {k: os.environ[k] for k in ("PATH", "LANG") if k in os.environ}; env["HOME"] = work           # allow-list, not deny-list
    def limits():
        if cpu[0]: resource.setrlimit(resource.RLIMIT_CPU, cpu)
        resource.setrlimit(resource.RLIMIT_FSIZE, (1_000_000, 1_000_000))
    p = subprocess.Popen([sys.executable, "-I", "-c", code], cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, start_new_session=True, preexec_fn=limits)                       # new session = own process group
    t0 = time.time()
    try: out, _ = p.communicate(timeout=timeout); how = "exit %d" % p.returncode if p.returncode >= 0 else "killed by " + signal.Signals(-p.returncode).name
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL); out, _ = p.communicate(); how = "TIMEOUT, group killed"
    out = out if len(out) <= cap else out[: cap // 2] + f"\n... [{len(out) - cap} chars omitted] ...\n" + out[-cap // 2:]
    return f"{how} in {time.time() - t0:.1f}s{' | output capped' if 'omitted' in out else ''} | {out.strip()[:70]!r}", p.pid

def group_alive(pgid):
    """Count non-zombie processes still in the group (a zombie is dead; it just has not been reaped yet)."""
    rows = subprocess.run(["ps", "-eo", "pgid=,stat="], capture_output=True, text=True).stdout.split("\n")
    return sum(1 for r in rows if r.split()[:1] == [str(pgid)] and not r.split()[1].startswith("Z"))

os.environ["DEMO_SECRET"] = "sk-not-a-real-key"
print("env secret      :", run("import os; print('DEMO_SECRET =', os.environ.get('DEMO_SECRET'))")[0])
print("flood stdout    :", run("print('x' * 1000000)")[0].split("|")[0:2])
print("file too big    :", run("try: open('f','wb').write(b'0' * 2_000_000)\nexcept OSError as e: print(type(e).__name__, e.strerror)")[0])
print("busy, soft=hard :", run("while True: pass", cpu=(1, 1))[0].split('|')[0])
print("busy, soft<hard :", run("while True: pass", cpu=(1, 3))[0].split('|')[0])
res, pid = run("import subprocess, time; subprocess.Popen(['sleep', '30']); time.sleep(30)", timeout=1.5)
time.sleep(0.3)
print("orphan child    :", res.split('|')[0], "| live processes left in group:", group_alive(pid))
