#!/usr/bin/env python3
"""Read-only structural checks for a Read My Mind skill and optional ZIP."""

import argparse
import hashlib
import re
import stat
import struct
import sys
import zipfile
import zlib
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


ALLOWED_SUFFIXES = {".md", ".yaml", ".html", ".png"}
EXPECTED_BOARDS = {
    f"assets/art-styles/board-{i:02}.png" for i in range(1, 6)
}
EXPECTED_ATLASES = {
    "assets/game-art-style-atlas.html", "assets/ui-style-atlas.html",
    "assets/game-hud-atlas.html", "assets/visual-terminology-atlas.html",
}
SUSPICIOUS_SCRIPT = {
    "network API": r"\b(?:fetch|XMLHttpRequest|sendBeacon|WebSocket|EventSource|importScripts|Worker|SharedWorker)\s*\(",
    "browser storage": r"\b(?:localStorage|sessionStorage|indexedDB|document\s*\.\s*cookie|navigator\s*\.\s*serviceWorker)\b",
    "dynamic code": r"\b(?:eval|Function|import)\s*\(",
}


class ValidationError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ValidationError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def is_link(path):
    return path.is_symlink() or (
        hasattr(path, "is_junction") and path.is_junction()
    )


def inside(path, root):
    try:
        path.resolve().relative_to(root)
        return True
    except ValueError:
        return False


def skill_files(root):
    require(root.is_dir(), f"Skill folder missing: {root.name}")
    files = {}
    seen = set()
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        require(not is_link(path), f"Linked path: {relative}")
        require(inside(path, root), f"Path escapes skill: {relative}")
        require(not any(part.startswith(".") for part in path.relative_to(root).parts),
                f"Hidden file or folder: {relative}")
        if path.is_dir():
            continue
        require(path.is_file(), f"Unexpected non-file: {relative}")
        require(relative == "LICENSE" or path.suffix.lower() in ALLOWED_SUFFIXES,
                f"Unexpected file type: {relative}")
        if relative == "LICENSE":
            notice = path.read_text(encoding="utf-8-sig")
            require(bool(notice.strip()) and "\0" not in notice,
                    "LICENSE must be a non-empty plain-text notice")
        if path.suffix.lower() == ".yaml":
            require(relative == "agents/openai.yaml", f"Unexpected YAML file: {relative}")
        require(relative.casefold() not in seen, f"Duplicate path: {relative}")
        seen.add(relative.casefold())
        files[relative] = path
    for required in {"SKILL.md"} | EXPECTED_BOARDS | EXPECTED_ATLASES:
        require(required in files, f"Missing required file: {required}")
    return files


def validate_frontmatter(path, slug):
    content = path.read_text(encoding="utf-8-sig")
    lines = content.splitlines()
    require(lines and lines[0].strip() == "---", "SKILL.md frontmatter missing")
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration as exc:
        raise ValidationError("SKILL.md frontmatter is not closed") from exc

    # This package uses simple scalar name and description fields. This is a
    # targeted structural check, not a general-purpose YAML parser.
    fields = {}
    for line in lines[1:end]:
        match = re.match(r"^([a-z][a-z0-9_-]*):\s*(.*?)\s*$", line)
        if not match:
            continue
        key, value = match.groups()
        if key in {"name", "description", "license"}:
            require(key not in fields, f"Duplicate frontmatter field: {key}")
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[key] = value

    name = fields.get("name", "")
    description = fields.get("description", "")
    require(0 < len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name),
            "Invalid skill name")
    require(name == slug == "read-my-mind", "Skill folder and name must be read-my-mind")
    require(0 < len(description) <= 1024 and description not in {"|", ">", "|-", ">-"},
            "Skill description must be a non-empty scalar of at most 1024 characters")
    if "license" in fields:
        require(fields["license"] == "MIT" and (path.parent / "LICENSE").is_file(),
                "MIT frontmatter must have the included LICENSE notice")
    require(any(line.strip() for line in lines[end + 1:]), "Skill instructions missing")


def check_markdown(path, root):
    text = path.read_text(encoding="utf-8-sig")
    count = 0
    for match in re.finditer(r"\]\(\s*(?:<([^>\n\r]+)>|([^\s)]+))", text):
        value = match.group(1) or match.group(2)
        if value.startswith("#"):
            continue
        parsed = urlsplit(value)
        if parsed.scheme in {"https", "http", "mailto"}:
            continue
        require(not parsed.scheme and not parsed.netloc,
                f"Unexpected Markdown link scheme in {path.name}: {value}")
        local = unquote(parsed.path)
        require(not local.startswith(("/", "\\")) and "\\" not in local,
                f"Absolute or nonportable Markdown link in {path.name}: {value}")
        if not local:
            continue
        target = path.parent / local
        require(inside(target, root), f"Markdown link escapes skill in {path.name}: {value}")
        require(target.exists(), f"Broken Markdown link in {path.name}: {value}")
        count += 1
    return count


def check_png(path):
    data = path.read_bytes()
    require(data.startswith(b"\x89PNG\r\n\x1a\n"), f"Missing PNG signature: {path.name}")
    pos = 8
    dimensions = None
    found_idat = False
    for _ in range(len(data) // 12):
        require(pos + 12 <= len(data), f"Truncated PNG chunk: {path.name}")
        length, kind = struct.unpack_from(">I4s", data, pos)
        require(pos + 12 + length <= len(data), f"Truncated PNG data: {path.name}")
        payload = data[pos + 8:pos + 8 + length]
        stored_crc = struct.unpack_from(">I", data, pos + 8 + length)[0]
        require(zlib.crc32(kind + payload) == stored_crc, f"PNG CRC mismatch: {path.name}")
        if dimensions is None:
            require(kind == b"IHDR" and length == 13, f"Invalid PNG header: {path.name}")
            dimensions = struct.unpack_from(">II", payload)
            require(all(0 < value <= 32768 for value in dimensions),
                    f"Invalid PNG dimensions: {path.name}")
        else:
            require(kind != b"IHDR", f"Duplicate PNG header: {path.name}")
        found_idat |= kind == b"IDAT"
        pos += 12 + length
        if kind == b"IEND":
            require(length == 0 and found_idat and pos == len(data),
                    f"Incomplete or trailing PNG data: {path.name}")
            # caBX (C2PA provenance) and other ancillary chunks stay intact.
            return dimensions
    raise ValidationError(f"PNG end chunk missing: {path.name}")


class AtlasParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []
        self.scripts = []
        self.styles = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag in {"iframe", "object", "embed", "form", "base"}:
            self.issues.append(f"unexpected {tag} element")
        if tag == "meta" and (attributes.get("http-equiv") or "").lower() == "refresh":
            self.issues.append("refresh redirect")
        if tag == "script":
            if "src" in attributes:
                self.issues.append("external script source")
            self.current = "script"
            self.scripts.append("")
        if tag == "style":
            self.current = "style"
            self.styles.append("")
        for attr, value in attrs:
            if attr.startswith("on") or attr == "srcdoc":
                self.issues.append(f"active HTML attribute {attr}")
            if attr in {"src", "href", "action", "data", "poster", "srcset"}:
                if value and re.search(r"(?i)(?:https?:|javascript:|file:|ftp:|^\s*//)", value):
                    self.issues.append(f"external or active {attr}")
            if attr == "style" and value:
                self.styles.append(value)

    def handle_endtag(self, tag):
        if self.current == tag:
            self.current = None

    def handle_data(self, data):
        if self.current == "script":
            self.scripts[-1] += data
        if self.current == "style":
            self.styles[-1] += data


def check_atlas(path):
    parser = AtlasParser()
    parser.feed(path.read_text(encoding="utf-8-sig"))
    parser.close()
    for script in parser.scripts:
        for behavior, pattern in SUSPICIOUS_SCRIPT.items():
            if re.search(pattern, script, flags=re.IGNORECASE):
                parser.issues.append(behavior)
    for css in parser.styles:
        if re.search(r"(?i)@import\b|url\(\s*['\"]?(?:https?:|//|javascript:|file:)", css):
            parser.issues.append("external CSS resource")
    require(len(parser.scripts) == 1, f"Unexpected script count: {path.name}")
    require(not parser.issues, f"Atlas source check failed in {path.name}: {', '.join(parser.issues)}")
    if path.name == "visual-terminology-atlas.html":
        image_paths = re.findall(r'"picture":"(technical-terms/[^"/]+\.png)"', path.read_text(encoding="utf-8"))
        require(bool(image_paths) and len(image_paths) == len(set(image_paths)), "Visual terminology entries must have unique pictures")
        pictured = {p.relative_to(path.parent).as_posix() for p in (path.parent / "technical-terms").glob("*.png")}
        require(set(image_paths) == pictured, "Visual terminology atlas does not match packaged pictures")
    # The UI atlas includes an optional user-triggered clipboard write of a
    # visible style phrase. Network and storage checks do not block that action.


def check_zip(path, files, slug):
    expected = {f"{slug}/{relative}": source for relative, source in files.items()}
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        seen = set()
        actual = set()
        for entry in entries:
            name = entry.filename
            parts = PurePosixPath(name).parts
            require("\\" not in name and not name.startswith("/") and parts
                    and parts[0] == slug and ".." not in parts,
                    f"Unsafe or unexpected ZIP path: {name}")
            require(name.casefold() not in seen, f"Duplicate ZIP path: {name}")
            seen.add(name.casefold())
            require(not (entry.flag_bits & 1), f"Encrypted ZIP entry: {name}")
            require(not stat.S_ISLNK(entry.external_attr >> 16), f"Linked ZIP entry: {name}")
            if entry.is_dir():
                require(any(key.startswith(name) for key in expected),
                        f"Unexpected ZIP directory: {name}")
                continue
            require(name in expected, f"Unexpected ZIP file: {name}")
            require(entry.file_size == expected[name].stat().st_size,
                    f"ZIP size mismatch: {name}")
            actual.add(name)
            require(archive.read(entry) == expected[name].read_bytes(), f"ZIP byte mismatch: {name}")
        require(actual == set(expected), "ZIP is missing one or more skill files")
        require(archive.testzip() is None, "ZIP integrity validation failed")
    print(f"ZIP OK: {len(expected)} files exactly match the skill")
    print(f"ZIP SHA-256: {sha256(path.read_bytes())}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", type=Path,
                        default=Path(__file__).resolve().parents[1] / "read-my-mind",
                        help="Path to the complete read-my-mind skill folder")
    parser.add_argument("--zip", type=Path, help="Optional skill ZIP to compare byte-for-byte")
    args = parser.parse_args()
    try:
        require(not is_link(args.skill), "Skill root must be a real folder")
        root = args.skill.resolve()
        files = skill_files(root)
        validate_frontmatter(files["SKILL.md"], root.name)
        link_count = 0
        png_count = 0
        atlas_count = 0
        for relative, source in files.items():
            if source.suffix.lower() == ".md":
                link_count += check_markdown(source, root)
            elif source.suffix.lower() == ".png":
                dimensions = check_png(source)
                if relative in EXPECTED_BOARDS:
                    require(dimensions == (1536, 1024), f"Unexpected art board size: {relative}")
                png_count += 1
            elif source.suffix.lower() == ".html":
                check_atlas(source)
                atlas_count += 1
        print(f"Skill OK: {len(files)} allowed files, {link_count} local Markdown links, "
              f"{png_count} PNGs, {atlas_count} HTML atlases")
        if args.zip:
            check_zip(args.zip, files, root.name)
        print("Static structure and source checks completed. Antivirus scanning is separate.")
        return 0
    except (ValidationError, OSError, UnicodeError, zipfile.BadZipFile, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
