"""Build a side-by-side environment of the server from a checkout, and check it. Windows.

    py -3 -I build_trial.py CHECKOUT NAME [--check-only]

CHECKOUT is a clean git checkout of the server; NAME is the new folder under %LOCALAPPDATA%\\PLT\\eda-agent, for example
upstream-trial-q. It refuses a folder that exists: a build is never changed after it was made, since Altium may have its scripts
loaded. It makes the venv, installs the package with the render and models3d extras, writes the scripts beside it, and then checks
that every Python file installed is the checkout's own and that both sides carry one script version. BUILD.json in the folder says
what it was made from.

It never touches Altium, an .mcp.json, or the machine-wide workspace pointer. Loading the build stays the operator's.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(os.environ["LOCALAPPDATA"]) / "PLT" / "eda-agent"
QUIET = {"creationflags": getattr(subprocess, "CREATE_NO_WINDOW", 0)}


def run(*cmd, env=None, cwd=None):
    done = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env=env, cwd=cwd, **QUIET)
    if done.returncode:
        raise SystemExit(f"FAILED: {' '.join(map(str, cmd))}\n{(done.stderr or done.stdout)[-1500:]}")
    return done.stdout.strip()


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def version(main_pas):
    found = re.search(r"SCRIPT_VERSION\s*=\s*'([^']+)'", main_pas.read_text(encoding="utf-8-sig", errors="replace"))
    return found.group(1) if found else ""


def compare(source, installed):
    """Names of Python files that differ, are missing, or are installed without being in the checkout."""
    a = {p.relative_to(source).as_posix(): p for p in source.rglob("*.py")}
    b = {p.relative_to(installed).as_posix(): p for p in installed.rglob("*.py")}
    b.pop("easyeda_extension/build.py", None)  # packed from the checkout's extensions folder
    return ([f"missing: {n}" for n in sorted(a.keys() - b.keys())] + [f"not in the checkout: {n}" for n in sorted(b.keys() - a.keys())]
            + [f"differs: {n}" for n in sorted(a.keys() & b.keys()) if digest(a[n]) != digest(b[n])])


def check(checkout, folder):
    problems = compare(checkout / "src" / "eda_agent", folder / "venv" / "Lib" / "site-packages" / "eda_agent")
    want, got = version(checkout / "scripts" / "altium" / "Main.pas"), version(folder / "scripts" / "Main.pas")
    if not want or want != got:
        problems.append(f"script version {got or 'none'}, the checkout has {want or 'none'}")
    if not (folder / "scripts" / "Altium_API.PrjScr").is_file():
        problems.append("no Altium_API.PrjScr")
    return want, problems


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2 or not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", args[1]):
        print(__doc__)
        return 2
    checkout, folder = pathlib.Path(args[0]).resolve(), ROOT / args[1]
    python = folder / "venv" / "Scripts" / "python.exe"
    if "--check-only" not in sys.argv:
        if folder.exists():
            raise SystemExit(f"{folder} exists: choose a new name")
        if run("git", "-C", checkout, "status", "--short"):
            raise SystemExit(f"{checkout} has uncommitted changes: a build is made from a commit")
        commit = run("git", "-C", checkout, "log", "-1", "--format=%H %s")
        folder.mkdir(parents=True)
        print("venv and package: a few minutes", flush=True)
        run(sys.executable, "-m", "venv", folder / "venv")
        run(python, "-m", "pip", "install", "-q", "--disable-pip-version-check", f"{checkout.as_posix()}[render,models3d]")
        # A pointer file of its own, so the machine-wide one still names the workspace in use.
        env = {**os.environ, "EDA_AGENT_POINTER_FILE": str(ROOT / "scratch" / "pointer-not-used.txt"),
               "EDA_AGENT_WORKSPACE": str(ROOT / "upstream-trial" / "workspace")}
        run(python, "-m", "eda_agent", "install-scripts", "--dest", folder / "scripts", env=env, cwd=folder)
        (folder / "BUILD.json").write_text(json.dumps({
            "commit": commit, "built": datetime.datetime.now().isoformat(timespec="minutes"),
            "script_version": version(folder / "scripts" / "Main.pas")}, indent=1), encoding="utf-8")
    number, problems = check(checkout, folder)
    for line in problems[:20]:
        print("  " + line)
    print(f"{args[1]}: script {number}, {len(problems)} problem(s)")
    if not problems:
        print(f"\nTo load it (the operator, in this order):\n 1. in Altium close the loaded script project, open\n      {folder / 'scripts' / 'Altium_API.PrjScr'}\n"
              f"    and run StartMCPServer\n 2. in the repo's .mcp.json: {python.as_posix()}\n 3. reload the window; app_context must say {number} on both sides")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
