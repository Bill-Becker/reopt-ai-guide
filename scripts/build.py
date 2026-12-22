#!/usr/bin/env python3
"""Check the skill and rebuild dist/. Uses only the Python standard library."""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "reopt-web-tool-guide"
DIST = ROOT / "dist"


def read_zip(path):
    """Return {filename: bytes} for a zip, or None if it is missing or damaged."""
    try:
        with zipfile.ZipFile(path) as archive:
            return {n: archive.read(n) for n in archive.namelist()}
    except (FileNotFoundError, zipfile.BadZipFile):
        return None


def main():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.+)", text, re.S)
    if not match:
        sys.exit("SKILL.md needs frontmatter between --- lines, then instructions")
    header, body = match.groups()
    meta = dict(line.split(": ", 1) for line in header.splitlines())

    errors = []
    name, description = meta.get("name", ""), meta.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"invalid name: {name!r}")
    if name != SKILL.name:
        errors.append("name must match the folder name")
    if not 0 < len(description) <= 1024:
        errors.append(f"description is {len(description)} characters (limit 1024)")
    if ": " in description:
        errors.append("description contains ': ', which breaks unquoted YAML")

    references = sorted((SKILL / "references").glob("*.md"))
    known = {p.name for p in references}
    for path in [SKILL / "SKILL.md", *references]:
        for link in re.findall(r"`(?:references/)?([\w-]+\.md)`", path.read_text(encoding="utf-8")):
            if link not in known:
                errors.append(f"{path.name} points to missing file {link}")
    for ref in known:
        if f"references/{ref}" not in body:
            errors.append(f"SKILL.md never mentions references/{ref}")
    if errors:
        sys.exit("\n".join(errors))

    DIST.mkdir(exist_ok=True)
    zip_path = DIST / f"{name}.zip"
    # Use LF line endings, so Windows, macOS and Linux all build the same content
    files = {
        path.relative_to(SKILL).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in [SKILL / "SKILL.md", *references]
    }
    # Compressed bytes can differ between computers, so compare contents and
    # rewrite the zip only when something in it has changed
    if read_zip(zip_path) != files:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
            for filename, data in files.items():
                info = zipfile.ZipInfo(filename, (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, data)

    parts = [body.strip(), "\n\n---\n\nThe reference files named above follow, one section each."]
    for path in references:
        parts.append(f"\n\n---\n\n<!-- references/{path.name} -->\n\n{path.read_text(encoding='utf-8').strip()}")
    single = DIST / f"{name}-single-file.md"
    single.write_bytes(("".join(parts) + "\n").encode("utf-8"))

    print(f"OK: description {len(description)} chars, SKILL.md {len(text.split())} words")
    for path in references:
        print(f"  {path.name}: {len(path.read_text(encoding='utf-8').split())} words")
    print(f"Up to date: {zip_path.name} and {single.name}")


if __name__ == "__main__":
    main()
