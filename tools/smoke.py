#!/usr/bin/env python3
"""Smoke test: installs every title for this machine through av and starts
it, to show that it runs here. Made for GitHub's macOS, Windows and Linux
runners (.github/workflows/smoke.yml), and runs the same anywhere av does.

For each title the catalog offers for this machine's platform:

1. `av install <id>` must succeed (download, checksum, unpack);
2. `av play <id>` runs in a pseudo-terminal of at least 100x30 (more when
   the title asks for it) for a few seconds, longer while it has not drawn
   yet (a slow start). It passes when it is still
   running then, or has exited cleanly, and has drawn something; it fails
   when it exits with an error or prints a loader error (a missing
   library, a binary for the wrong processor);
3. the title is stopped and uninstalled again, unless it was installed
   before the test.

MUDs (a connection, not a program) are left out. The result is a table on
stdout, also written to the job summary in GitHub Actions; the exit code is
1 when any title failed.

  python3 tools/smoke.py                 every title for this machine
  python3 tools/smoke.py tessera zork1   just these
Needs av on PATH. AV_CATALOG_URL works as for av itself. On Windows it
needs pywinpty (pip install pywinpty) for the pseudo-terminal.
"""
import json, os, platform, re, shutil, subprocess, sys, threading, time, urllib.request

RUN_FOR = float(os.environ.get("SMOKE_SECONDS", "4"))
# a title still starting up (nothing drawn yet) gets up to this long in all
PATIENCE = float(os.environ.get("SMOKE_PATIENCE", "20"))
CATALOG = os.environ.get("AV_CATALOG_URL", "https://asciiverse.sh/catalog.json")
WINDOWS = sys.platform == "win32"
LOADER = re.compile(
    r"error while loading shared libraries|cannot open shared object|GLIBC_[0-9.]+' not found"
    r"|dyld(\[\d+\])?: |Library not loaded|Bad CPU type|cannot execute binary|Exec format error"
    r"|is not a valid Win32 application|0xc000007b|was not found\. Reinstalling", re.I)
ANSI = re.compile(rb"\x1b\[[0-9;?<>=]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(\x07|\x1b\\)|\x1b[()][0-9A-Za-z]|\x1b.")


def answers(data, cols, rows, cur=None, pend=None):
    """What a terminal would reply to the queries in data: titles (and ConPTY
    itself) ask, and some wait for the reply before they draw anything. cur
    is the cursor [row, col], kept across calls: some titles find the screen
    size by moving the cursor far down and right and asking where it is.
    pend ([bytes], kept across calls) holds a query cut off at the end of
    data until the next call: ConPTY passes output on a few bytes at a time,
    so a query such as \x1b[6n can arrive as \x1b[ and 6n, and a title
    that waits for its reply (notcurses does, with no timeout) would never
    draw."""
    if cur is None:
        cur = [1, 1]
    if pend is not None:
        data = pend[0] + data
        cut = re.search(rb"\x1b(\[[0-9;?<>=]*)?$", data)
        pend[0] = data[cut.start():] if cut else b""
        if cut:
            data = data[:cut.start()]
    out = b""
    for q in re.finditer(rb"\x1b\[(\??)([0-9;]*)([a-zA-Z])", data):
        private, args, final = q.groups()
        nums = [int(n) if n else 0 for n in args.split(b";")] if args else []
        n1 = max(nums[0], 1) if nums else 1
        if not private and final in b"Hf":
            r = max(nums[0], 1) if nums else 1
            c = max(nums[1], 1) if len(nums) > 1 else 1
            cur[:] = [min(r, rows), min(c, cols)]
        elif not private and final == b"A":
            cur[0] = max(cur[0] - n1, 1)
        elif not private and final == b"B":
            cur[0] = min(cur[0] + n1, rows)
        elif not private and final == b"C":
            cur[1] = min(cur[1] + n1, cols)
        elif not private and final == b"D":
            cur[1] = max(cur[1] - n1, 1)
        elif final == b"c" and not private and args in (b"", b"0"):
            out += b"\x1b[?62;22c"                       # device attributes: VT220 with color
        elif final == b"n" and args == b"6":
            out += b"\x1b[%d;%dR" % (cur[0], cur[1])     # cursor position
        elif final == b"t" and args == b"18":
            out += b"\x1b[8;%d;%dt" % (rows, cols)       # text area in cells
        elif final == b"t" and args == b"14":
            out += b"\x1b[4;%d;%dt" % (rows * 16, cols * 8)  # text area in pixels
    return out


def targets():
    """Platform keys this machine runs, best first."""
    arch = {"amd64": "x86_64", "x86_64": "x86_64", "arm64": "aarch64", "aarch64": "aarch64"}[platform.machine().lower()]
    if sys.platform == "darwin":
        return [f"{arch}-apple-darwin"]
    if WINDOWS:
        return [f"{arch}-pc-windows-msvc", f"{arch}-pc-windows-gnu"]
    return [f"{arch}-unknown-linux-musl", f"{arch}-unknown-linux-gnu"]


def run_in_pty(cmd, cols, rows, seconds):
    """(still running, exit code or None, output bytes)."""
    if WINDOWS:
        from winpty import PtyProcess  # pywinpty
        p = PtyProcess.spawn(subprocess.list2cmdline(cmd), dimensions=(rows, cols))
        chunks = []
        cur, pend = [1, 1], [b""]

        def reader():
            while True:
                try:
                    data = p.read(4096).encode("utf-8", "replace")
                    chunks.append(data)
                    if reply := answers(data, cols, rows, cur, pend):
                        p.write(reply.decode())
                except EOFError:
                    return
                except Exception:
                    return
        threading.Thread(target=reader, daemon=True).start()
        start = time.time()
        while p.isalive() and (time.time() < start + seconds or
                               (time.time() < start + PATIENCE and visible(b"".join(chunks)) < 10)):
            time.sleep(0.1)
        alive = p.isalive()
        code = None if alive else p.exitstatus
        if alive:
            p.terminate(force=True)
        time.sleep(0.3)
        return alive, code, b"".join(chunks)

    import fcntl, pty, select, signal, struct, termios
    pid, fd = pty.fork()
    if pid == 0:
        # the size first: a title that reads it at once must not see 0x0
        fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))
        os.environ.update(TERM="xterm-256color", COLORTERM="truecolor", LANG="C.UTF-8")
        try:
            os.execvp(cmd[0], cmd)
        finally:
            os._exit(127)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))
    out, start, code, cur, pend = [], time.time(), None, [1, 1], [b""]
    while time.time() < start + seconds or (time.time() < start + PATIENCE and visible(b"".join(out)) < 10):
        r, _, _ = select.select([fd], [], [], 0.1)
        if r:
            try:
                data = os.read(fd, 65536)
            except OSError:
                data = b""
            if data:
                out.append(data)
                if reply := answers(data, cols, rows, cur, pend):
                    os.write(fd, reply)
        done, status = os.waitpid(pid, os.WNOHANG)
        if done:
            code = os.waitstatus_to_exitcode(status)
            break
    alive = code is None
    if alive:
        for sig in (signal.SIGTERM, signal.SIGKILL):
            try:
                os.killpg(os.getpgid(pid), sig)
            except (ProcessLookupError, PermissionError):
                try:
                    os.kill(pid, sig)
                except ProcessLookupError:
                    pass
            time.sleep(0.5)
            if os.waitpid(pid, os.WNOHANG)[0]:
                break
    try:
        while select.select([fd], [], [], 0)[0]:
            data = os.read(fd, 65536)
            if not data:
                break
            out.append(data)
    except OSError:
        pass
    os.close(fd)
    return alive, code, b"".join(out)


def visible(output):
    return len(re.sub(rb"\s", b"", ANSI.sub(b"", output)))


def main():
    av = shutil.which("av")
    if not av:
        sys.exit("av is not on PATH")
    # the website turns away Python's default user agent (403), so name ourselves
    req = urllib.request.Request(CATALOG, headers={"User-Agent": "asciiverse-smoke"})
    with urllib.request.urlopen(req, timeout=60) as r:
        catalog = json.load(r)
    mine = targets()
    wanted = set(sys.argv[1:])
    titles = [t for id_, t in sorted(catalog["titles"].items())
              if t.get("kind") != "mud" and (not wanted or id_ in wanted)
              and any(k in (t.get("platforms") or {}) for k in mine)]
    print(f"{len(titles)} titles for {', '.join(mine)}, av at {av}", flush=True)

    # titles this machine already had stay installed afterwards
    listed = subprocess.run([av, "list", "installed"], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL).stdout
    had = {l.split()[1] for l in listed.splitlines() if l.startswith("\u25cf ") and len(l.split()) > 1}

    results = []
    for t in titles:
        id_ = t["id"]
        size = t.get("min_terminal") or {}
        cols, rows = max(100, size.get("cols", 0)), max(30, size.get("rows", 0))
        started = time.time()
        inst = subprocess.run([av, "install", id_], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
        if inst.returncode:
            msg = (inst.stderr or inst.stdout).strip().splitlines()[-1:] or ["?"]
            results.append((id_, "FAIL", f"install: {msg[0][:120]}"))
        else:
            alive, code, out = run_in_pty([av, "play", id_], cols, rows, RUN_FOR)
            text = ANSI.sub(b"", out).decode("utf-8", "replace")
            if m := LOADER.search(text):
                line = next((l for l in text.splitlines() if m.group(0) in l), m.group(0))
                results.append((id_, "FAIL", f"loader: {line.strip()[:120]}"))
            elif not alive and code != 0 and not (t.get("kind") == "program" and visible(out) >= 10):
                # (a player of story files, given none, prints its usage and exits)
                tail = " ".join(text.split())[-120:]
                results.append((id_, "FAIL", f"exit {code}: {tail}"))
            elif visible(out) < 10:
                # show what did arrive, so a quiet title can be told from a deaf test
                results.append((id_, "FAIL", "drew nothing" + ("" if alive else f" (exit {code})")
                                + f", {len(out)} bytes: {out[-80:]!r}"))
            else:
                results.append((id_, "ok", "running" if alive else f"exited {code}"))
            if id_ not in had:
                subprocess.run([av, "uninstall", id_], capture_output=True, stdin=subprocess.DEVNULL)
        print(f"{results[-1][1]:4}  {id_:28} {results[-1][2]}  ({time.time() - started:.0f}s)", flush=True)
        if results[-1][1] != "ok":
            # the end of the title's own log, indented, to see why
            log = re.search(r"Full log: (\S+)", text) if inst.returncode == 0 else None
            try:
                with open(os.path.expanduser(log.group(1)), encoding="utf-8", errors="replace") as f:
                    tail = f.read()[-1500:]
            except (AttributeError, OSError):
                tail = ""
            for line in ANSI.sub(b"", tail.encode()).decode("utf-8", "replace").splitlines()[-25:]:
                print(f"      | {line}", flush=True)

    failed = [r for r in results if r[1] != "ok"]
    print(f"\n{len(results) - len(failed)} of {len(results)} ran on {mine[0]}")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as f:
            f.write(f"### {mine[0]}: {len(results) - len(failed)} of {len(results)} ran\n\n")
            if failed:
                f.write("| title | what happened |\n|---|---|\n")
                for id_, _, why in failed:
                    f.write(f"| {id_} | {why.replace('|', '/')} |\n")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
