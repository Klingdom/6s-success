#!/usr/bin/env python3
"""
Prove ops/preflight.py's gate_no_zero_byte_tracked_file() catches a tracked
site/ or build/ file truncated to 0 bytes, restores it from the committed
blob, and stays silent everywhere it should.

Found 2026-12-05, this operator, the hard way: a backgrounded preflight.py
run was killed (this sandbox's own documented background ceiling) while a
generator had open(path, "w") on a live article page, which truncates on
open and only writes content afterward. The kill left
site/articles/how-to-organize-a-living-room.html, a real tracked page, at
exactly 0 bytes in the working tree. Every other gate that touched it named
a symptom (missing footer, missing skip link, missing consult button)
rather than the cause. Caught before anything was committed; this gate and
test are the backstop for the next time a run gets killed mid-write,
whether by a second concurrent copy (the actual cause here) or anything
else that sends a kill signal at the wrong moment.

Run:  python ops/tests/test_gate_no_zero_byte_tracked_file.py
"""
import io
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402


def _repo(files):
    """Build a throwaway git repo under tmp with the given {rel_path: bytes}
    committed, and return (tmp_root, path-> abs path helper)."""
    tmp = tempfile.mkdtemp()
    subprocess.run(["git", "init", "-q"], cwd=tmp, capture_output=True)
    for rel, content in files.items():
        full = os.path.join(tmp, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        io.open(full, "wb").write(content)
    subprocess.run(["git", "-c", "user.email=t@example.com",
                    "-c", "user.name=t", "add", "-A"], cwd=tmp,
                   capture_output=True)
    subprocess.run(["git", "-c", "user.email=t@example.com",
                    "-c", "user.name=t", "commit", "-q", "-m", "initial"],
                   cwd=tmp, capture_output=True)
    return tmp


def _run_gate(tmp):
    old_root = preflight.ROOT
    preflight.ROOT = tmp
    preflight.FAIL, preflight.WARN = [], []
    try:
        preflight.gate_no_zero_byte_tracked_file()
        return list(preflight.FAIL)
    finally:
        preflight.ROOT = old_root


def test_clean_tree_passes():
    tmp = _repo({"site/robots.txt": b"User-agent: *\n",
                 "build/listings/L1.json": b"{}"})
    fails = _run_gate(tmp)
    assert fails == [], f"expected no failure on a clean tree, got {fails}"


def test_truncated_tracked_html_caught_and_restored():
    tmp = _repo({"site/articles/how-to-organize-a-living-room.html":
                 b"<html>real content</html>"})
    target = os.path.join(tmp, "site", "articles",
                           "how-to-organize-a-living-room.html")
    io.open(target, "wb").close()
    assert os.path.getsize(target) == 0, "setup failed to truncate the file"

    fails = _run_gate(tmp)
    assert len(fails) == 1 and fails[0][0] == "zero-byte-tracked-file", fails
    assert "how-to-organize-a-living-room.html" in fails[0][1], fails[0][1]

    restored = io.open(target, "rb").read()
    assert restored == b"<html>real content</html>", (
        f"gate must restore the committed bytes, got {restored!r}")


def test_multiple_truncated_files_all_restored():
    tmp = _repo({"site/a.html": b"<html>a</html>",
                 "site/b.html": b"<html>b</html>",
                 "site/c.html": b"<html>c</html>"})
    for name in ("a.html", "b.html"):
        io.open(os.path.join(tmp, "site", name), "wb").close()
    fails = _run_gate(tmp)
    assert len(fails) == 1 and fails[0][0] == "zero-byte-tracked-file", fails
    assert "a.html" in fails[0][1] and "b.html" in fails[0][1], fails[0][1]
    assert "c.html" not in fails[0][1], fails[0][1]
    for name, expected in (("a.html", b"<html>a</html>"),
                           ("b.html", b"<html>b</html>"),
                           ("c.html", b"<html>c</html>")):
        got = io.open(os.path.join(tmp, "site", name), "rb").read()
        assert got == expected, (name, got)


def test_untracked_zero_byte_file_not_reported():
    """An untracked empty file is a different shape (a new stray, not a
    corrupted committed one) and is git ls-files's business to not list,
    not this gate's to restore: there is nothing in git to restore it
    from. Scope stays to what git already tracks."""
    tmp = _repo({"site/robots.txt": b"User-agent: *\n"})
    io.open(os.path.join(tmp, "site", "new_untracked.html"), "wb").close()
    fails = _run_gate(tmp)
    assert fails == [], f"an untracked empty file must not be reported, got {fails}"


def test_zero_byte_file_outside_scoped_extensions_not_reported():
    """A 0-byte tracked file whose extension EXTS still does not list (a
    font file this codebase does not track, for instance) stays out of
    scope on purpose: EXTS is not "every tracked file ever"."""
    tmp = _repo({"site/assets/fonts/placeholder.ttf": b""})
    fails = _run_gate(tmp)
    assert fails == [], (
        f"an out-of-scope extension must not be reported, got {fails}")


def test_zero_byte_tracked_binary_asset_caught_and_restored():
    """Widened 2026-12-17, PM check-in: this cycle's own backgrounded
    preflight run truncated a tracked Etsy listing .png to 0 bytes the
    same way the 2026-12-05 incident truncated an .html page, and EXTS did
    not cover it, so this gate said nothing while a thousand-plus tracked
    .jpg/.webp/.avif/.png/.pdf/.epub files sat unprotected. Caught by hand
    that time; EXTS now covers the binary asset types site/ and build/
    actually track, so the same shape restores automatically."""
    tmp = _repo({"build/listings/etsy/hero.png": b"\x89PNG-real-bytes"})
    target = os.path.join(tmp, "build", "listings", "etsy", "hero.png")
    io.open(target, "wb").close()
    assert os.path.getsize(target) == 0, "setup failed to truncate the file"

    fails = _run_gate(tmp)
    assert len(fails) == 1 and fails[0][0] == "zero-byte-tracked-file", fails
    assert "hero.png" in fails[0][1], fails[0][1]

    restored = io.open(target, "rb").read()
    assert restored == b"\x89PNG-real-bytes", (
        f"gate must restore the committed bytes, got {restored!r}")


def test_zero_byte_file_outside_site_or_build_not_reported():
    tmp = _repo({"CLAUDE.md": b"# rules\n"})
    io.open(os.path.join(tmp, "CLAUDE.md"), "wb").close()
    fails = _run_gate(tmp)
    assert fails == [], (
        f"a file outside site/ and build/ must not be reported, got {fails}")


def test_zero_byte_tracked_json_under_build_caught():
    tmp = _repo({"build/listings/L1.json": b'{"ok": true}'})
    target = os.path.join(tmp, "build", "listings", "L1.json")
    io.open(target, "wb").close()
    fails = _run_gate(tmp)
    assert len(fails) == 1 and fails[0][0] == "zero-byte-tracked-file", fails
    assert "L1.json" in fails[0][1], fails[0][1]
    assert io.open(target, "rb").read() == b'{"ok": true}'


def test_runs_right_after_gate_no_stray_probe_files_in_main():
    src = io.open(os.path.join(ROOT, "ops", "preflight.py"),
                  encoding="utf-8").read()
    start = src.index("\ndef main(")
    body = src[start:]
    probe_pos = body.index("run_gate(gate_no_stray_probe_files)")
    zero_pos = body.index("run_gate(gate_no_zero_byte_tracked_file)")
    existing_pos = body.index("run_gate(gate_existing")
    assert probe_pos < zero_pos < existing_pos, (
        "gate_no_zero_byte_tracked_file must run early, right after "
        "gate_no_stray_probe_files and before gate_existing, so a killed "
        "run's truncated file is restored before anything else misreads "
        "the symptom")
    assert body.count("run_gate(gate_no_zero_byte_tracked_file)") == 1, (
        "the gate must be wired into main() exactly once")


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    ok = 0
    for t in tests:
        t()
        ok += 1
    print(f"OK: gate_no_zero_byte_tracked_file, {ok}/{len(tests)} checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
