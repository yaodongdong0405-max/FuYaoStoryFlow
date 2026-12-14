"""Build the text-only ZIP. Usage: python3 tools/package_skill.py OUTPUT_DIRECTORY"""

import argparse
import hashlib
import io
from pathlib import Path, PurePosixPath
import posixpath
import re
from zipfile import ZipFile, ZipInfo

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "fuyao-storyflow"
PAGES = ("alternatives", "diagnosis", "director", "evidence", "intent", "performance", "rewrite")
FILES = ("SKILL.md", "agents/openai.yaml", *(f"references/{name}.md" for name in PAGES))


def check_metadata(main, ui):
    """Check this project's single-line metadata conventions before packaging."""
    header = re.match(r"\A---\n(.*?)\n---\n(?=\s*\S)", main, re.S)
    if not header:
        raise ValueError("Missing or unclosed SKILL.md front matter")
    fields = header.group(1)
    if re.findall(r"^name:[ \t]*(.*)$", fields, re.M) != [SOURCE.name]:
        raise ValueError("Directory and skill name differ")
    descriptions = re.findall(r"^description:[ \t]*(.*)$", fields, re.M)
    if len(descriptions) != 1 or not descriptions[0].strip(" \t\"'"):
        raise ValueError("Expected one non-empty skill description")
    version = re.findall(r'^  version: "(\d+\.\d+\.\d+)"$', fields, re.M)
    if len(version) != 1:
        raise ValueError("Expected a three-part metadata version")
    prompts = re.findall(r"^  default_prompt:[ \t]*(.*)$", ui, re.M)
    if len(prompts) != 1 or re.findall(r"\$([A-Za-z0-9_-]+)", prompts[0]) != [SOURCE.name]:
        raise ValueError("UI prompt must invoke the bundled skill by its exact name")
    return version[0]


def check_links(members):
    """Resolve inline Markdown links against the archive, not the developer's disk."""
    linked = set()
    for name, content in members.items():
        if not name.endswith(".md"):
            continue
        for url in re.findall(r"\]\(([^)]+)\)", content.decode("utf-8")):
            if url.startswith(("https://", "#")):
                continue
            target = posixpath.normpath(str(PurePosixPath(name).parent / url.split("#", 1)[0]))
            if target not in members:
                raise ValueError(f"Unbundled link in {name}: {url}")
            if name == "SKILL.md":
                linked.add(target)
    if linked != set(FILES[2:]):
        raise ValueError("Check reference links and package allowlist")


def collect():
    """Use an explicit allowlist so drafts, evaluation prompts and local files stay out."""
    members = {}
    for name in FILES:
        path = SOURCE / name
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f"Missing or linked file: {name}")
        text = path.read_text(encoding="utf-8")
        if not text.strip() or "\x00" in text or "[TODO" in text:
            raise ValueError(f"Incomplete file: {name}")
        members[name] = text.encode("utf-8")
    version = check_metadata(members["SKILL.md"].decode(), members["agents/openai.yaml"].decode())
    check_links(members)
    return version, members


def build(output):
    version, members = collect()
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, data in members.items():
            entry = ZipInfo(f"{SOURCE.name}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    payload = buffer.getvalue()
    with ZipFile(io.BytesIO(payload)) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP verification failed")
    output.mkdir(parents=True, exist_ok=True)
    target = output / f"FuYaoStoryFlow-v{version}.zip"
    if not target.exists():
        with target.open("xb") as dest:
            dest.write(payload)
    elif target.read_bytes() != payload:
        raise FileExistsError("Archive differs. Choose a new directory or bump the version.")
    print(f"{hashlib.sha256(payload).hexdigest()}  {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
