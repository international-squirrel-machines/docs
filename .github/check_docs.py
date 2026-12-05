"""Verify migrated ordinary docs and local Markdown links offline."""
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

HISTORICAL_ALLOWED = {
    "docs/HANDOFF.md", "docs/branding.md", "docs/ci.md", "docs/design-principles.md",
    "docs/devices/drawing-pads.md", "docs/devices/memory.md",
}
CURRENT_ALLOWED = {
    "HANDOFF.md", "branding.md", "ci.md", "design-principles.md",
    "roadmap.md", "military-sibling-roadmap-status.md",
    "devices/README.md",
    "devices/drawing-pads.md", "devices/memory.md",
    "devices/aircraft-carrier.md", "devices/fighter-jet.md", "devices/gundam.md",
    "devices/hypersonic-bomber.md", "devices/rocket.md", "devices/satellite.md",
    "devices/sonar.md", "devices/space-station.md", "devices/submarine.md",
    "devices/subsonic-bomber.md", "devices/supersonic-bomber.md", "devices/warship.md",
}
ROOT = Path.cwd().resolve()
commits = subprocess.check_output(["git", "rev-list", "HEAD"], text=True).splitlines()
for commit in commits:
    paths = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", commit, "--", "docs"], text=True
    ).splitlines()
    if not set(paths) <= HISTORICAL_ALLOWED:
        raise ValueError(f"{commit}: history contains unapproved documentation")

present = {
    p.relative_to(ROOT).as_posix()
    for p in ROOT.rglob("*.md")
    if ".git" not in p.parts and p.relative_to(ROOT).as_posix() != "README.md"
}
if present != CURRENT_ALLOWED:
    raise ValueError(
        "The checked-out documentation differs from the migration allowlist: "
        f"missing={sorted(CURRENT_ALLOWED - present)} unexpected={sorted(present - CURRENT_ALLOWED)}"
    )

for path in [Path("README.md"), *map(Path, sorted(CURRENT_ALLOWED))]:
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
