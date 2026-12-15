"""Verify the packaged research files with Python's standard library."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
lines = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
paths = set()
bad = []
for line in lines:
    digest, name = line.split("  ", 1)
    file = (root / name).resolve()
    if not file.is_relative_to(root) or name in paths:
        raise SystemExit(f"Unexpected path {name}")
    paths.add(name)
    if not file.is_file() or sha256(file.read_bytes()).hexdigest() != digest:
        bad.append(name)
if len(paths) != 155:
    raise SystemExit(f"Expected 155 entries, found {len(paths)}")
if bad:
    raise SystemExit("Changed or missing research files\n" + "\n".join(bad))
print(f"Verified SHA-256 for {len(paths)} research files.")
