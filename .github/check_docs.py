"""Verify migrated ordinary docs and local Markdown links offline."""
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ALLOWED = {
    "docs/HANDOFF.md", "docs/branding.md", "docs/ci.md", "docs/design-principles.md",
    "docs/devices/drawing-pads.md", "docs/devices/memory.md",
}
ROOT = Path.cwd().resolve()
commits = subprocess.check_output(["git", "rev-list", "HEAD"], text=True).splitlines()
for commit in commits:
    paths = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", commit, "--", "docs"], text=True
    ).splitlines()
    if not set(paths) <= ALLOWED:
        raise ValueError(f"{commit}: history contains unapproved documentation")

if {p.as_posix() for p in Path("docs").rglob("*.md")} != ALLOWED:
    raise ValueError("The checked-out documentation differs from the migration allowlist")

for path in [Path("README.md"), *map(Path, sorted(ALLOWED))]:
    for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme:
            if url.scheme != "https" or not url.netloc:
                raise ValueError(f"{path}: invalid external link {target}")
            continue
        if not url.path:
            continue
        resolved = (path.parent / unquote(url.path)).resolve()
        if not resolved.is_relative_to(ROOT) or not resolved.is_file():
            raise ValueError(f"{path}: broken local link {target}")
print(f"Checked local links and allowlisted docs across {len(commits)} commits.")
