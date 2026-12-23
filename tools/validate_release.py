#!/usr/bin/env python3
"""Read-only structural checks for a Read My Mind skill and optional ZIP."""

import argparse
import base64
import hashlib
import json
import re
import stat
import struct
import sys
import wave
import zipfile
import zlib
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


ALLOWED_SUFFIXES = {".md", ".yaml", ".html", ".png", ".jpg"}
EXPECTED_BOARDS = {
    f"assets/art-styles/board-{i:02}.png" for i in range(1, 6)
}
EXPECTED_ATLASES = {
    "assets/design-clinic.html", "assets/game-art-style-atlas.html", "assets/ui-style-atlas.html",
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


def check_jpeg(path):
    """Check the envelope and dimensions. Pixel decoding is a separate browser test."""
    data = path.read_bytes()
    require(data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"),
            f"Missing JPEG markers: {path.name}")
    pos = 2
    size = None
    while pos + 4 <= len(data):
        require(data[pos] == 255, f"Bad JPEG marker: {path.name}")
        marker = data[pos+1]
        length = int.from_bytes(data[pos+2:pos+4], "big")
        require(2 <= length <= len(data)-pos-2, f"Truncated JPEG segment: {path.name}")
        if marker in {0xC0, 0xC1, 0xC2}:
            require(length >= 8 and size is None, f"Bad JPEG frame: {path.name}")
            size = struct.unpack_from(">HH", data, pos+5)
        if marker == 0xDA:
            expected = (924, 840) if path.parent.name == "field-notes" else (720, 1280)
            require(size == expected, f"Unexpected example size: {path.name}")
            return
        pos += 2 + length
    raise ValidationError(f"Missing JPEG scan: {path.name}")


def check_comparisons(root, files):
    def read_data(name, key):
        data = (root / "assets" / name).read_text(encoding="utf-8")
        marker = f"const {key} = "
        require(data.count(marker) == 1, f"Missing gallery data: {name}")
        return json.JSONDecoder().raw_decode(data.split(marker, 1)[1])[0]

    atlas = read_data("game-hud-atlas.html", "entries")
    cases = read_data("design-clinic.html", "cases")
    scenes, terms = atlas["scenes"], atlas["terms"]
    require(len(scenes) == 16 and len(terms) == 48 and len(cases) == 8,
            "Unexpected HUD scene, term or comparison count")
    for group, width in [(scenes, 11), (terms, 7), (cases, 14)]:
        require(all(len(row) == width and all(isinstance(s, str) and s.strip()
                    for s in row) for row in group), "Incomplete example record")
        require(len(set(row[0] for row in group)) == len(group), "Duplicate example ID")
    scene_pics = {s[0] for s in scenes}
    term_pics = {s[0] for s in terms}
    pairs = {p for c in cases for p in c[4:6]}
    require(all(c[4] != c[5] and c[6] != c[7] for c in cases),
            "Each pair needs two distinct pictures and descriptions")
    require(len(pairs) == 16 and len(pairs & scene_pics) == 3, "Unexpected shared images")
    refs = scene_pics | term_pics | pairs | {"design-clinic/idle-garden.jpg"}
    assets = {k[7:] for k in files if k.startswith(
        ("assets/game-huds/", "assets/design-clinic/"))}
    require(refs == assets, "Gallery files and example records disagree")
    require(len({sha256((root / "assets" / f).read_bytes()) for f in refs}) == len(refs),
            "Duplicate gallery picture")
    print("Examples OK: 16 scenes, 48 HUD terms, 8 before/after pairs and the demo")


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


def check_studio(destination):
    """Verify every embedded source, its position in the player and sample metadata."""
    root = Path(__file__).resolve().parents[1] / "docs"
    studio = root / "studio"
    source = studio / "production-lab.html"
    check_atlas(source)
    actual = (destination / source.name).read_text(encoding="utf-8")
    expected = source.read_text(encoding="utf-8")
    clips = ["roll.mp4", "cup.mp4", "bounce.mp4"]
    takes = json.loads((studio / "listening-notes.json").read_text(encoding="utf-8"))["takes"]
    audio = [f"{pair}-{side}.wav" for pair in ("train", "oven", "turn") for side in "ab"]
    require(sorted(t["file"] for t in takes) == sorted(audio), "Voice sample list differs")
    for t in takes:
        path = studio / t["file"]
        require(sha256(path.read_bytes()) == t["sha256"], f"Voice digest differs for {path.name}")
        with wave.open(str(path), "rb") as wav:
            require(wav.getnchannels() == 1 and wav.getsampwidth() == 2
                    and wav.getframerate() == t["rate"] == 24000
                    and wav.getnframes() == round(t["seconds"] * wav.getframerate()),
                    f"Voice metadata differs for {path.name}")
        require(t["text"] in expected, f"Missing transcript for {path.name}")
    photos = [f"../images/field-notes/{name}.png"
              for name in ("station", "sound", "town", "festival", "swarm", "shops")]
    assets = {sha256((studio / rel).read_bytes()): rel for rel in clips + audio + photos}
    require(len(assets) == 15, "Duplicated lab inputs")
    found = set()

    def restore(match):
        mime, blob = match.groups()
        rel = assets.get(sha256(base64.b64decode(blob, validate=True)))
        require(rel is not None and rel not in found, "Unknown or repeated lab asset")
        require(mime == {".mp4": "video/mp4", ".wav": "audio/wav", ".png": "image/png"}[Path(rel).suffix],
                f"Wrong data type for {rel}")
        found.add(rel)
        return f'"{rel}"'

    restored = re.sub(r'"data:(video/mp4|audio/wav|image/png);base64,([A-Za-z0-9+/=]+)"', restore, actual)
    require(restored == expected and found == set(assets.values()), "Lab content differs from original")
    print("Offline OK: production-lab.html, 3 video clips, 6 synthetic voices and 6 art studies")


def check_downloads(destination, files, slug):
    """Check all standalone files and every embedded image against the source."""
    def read_atlas(path):
        content = path.read_text(encoding="utf-8-sig")
        parser = AtlasParser()
        parser.feed(content)
        parser.close()
        require(not parser.issues, f"Unexpected resource in {path.name}")
        require(len(parser.scripts) == 1, f"Expected one inline script in {path.name}")
        return content

    entries = ["read-my-mind.zip"] + [Path(item).name for item in sorted(EXPECTED_ATLASES)]
    entries.append("production-lab.html")
    ledger = (destination / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines()
    expected = [sha256((destination / name).read_bytes()) + "  " + name for name in entries]
    require(sorted(ledger) == sorted(expected), "Download checksums or names differ")
    check_zip(destination / entries[0], files, slug)
    total = sum(p.stat().st_size for p in files.values())
    require(total < 30_000_000, "Skill exceeds the uncompressed size budget")
    print(f"Uncompressed size: {total:,} bytes")
    for item in sorted(EXPECTED_ATLASES):
        source = read_atlas(files[item])
        download = read_atlas(destination / Path(item).name)
        local_pattern = r'(?:"|\x27)((?:game-huds|art-styles|technical-terms|design-clinic)/[a-z0-9-]+[.](?:png|jpg))(?:"|\x27)'
        local = re.findall(local_pattern, source)
        require(not re.search(local_pattern, download),
                f"Relative picture still present in {item}")
        expected = Counter(sha256(files["assets/" + key].read_bytes()) for key in local)
        embedded = re.findall(r'data:image/(?:png|jpeg);base64,([A-Za-z0-9+/=]+)', download)
        actual = Counter(sha256(base64.b64decode(value, validate=True)) for value in embedded)
        require(actual == expected, f"Standalone picture mismatch: {item}")
        if not local:
            require(download == source, f"Unexpected standalone changes: {item}")
        print(f"Offline OK: {Path(item).name}, {len(local)} matching embedded pictures")
    check_studio(destination)
    print("All seven downloads match SHA256SUMS.txt")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", type=Path,
                        default=Path(__file__).resolve().parents[1] / "read-my-mind",
                        help="Path to the complete read-my-mind skill folder")
    parser.add_argument("--zip", type=Path, help="Optional skill ZIP to compare byte-for-byte")
    parser.add_argument("--downloads", type=Path,
                        help="Directory with the skill ZIP, six standalone HTML downloads and checksums")
    args = parser.parse_args()
    try:
        require(not is_link(args.skill), "Skill root must be a real folder")
        root = args.skill.resolve()
        files = skill_files(root)
        validate_frontmatter(files["SKILL.md"], root.name)
        link_count = 0
        png_count = 0
        atlas_count = 0
        jpeg_count = 0
        check_comparisons(root, files)
        for relative, source in files.items():
            if source.suffix.lower() == ".md":
                link_count += check_markdown(source, root)
            elif source.suffix.lower() == ".jpg":
                check_jpeg(source)
                jpeg_count += 1
            elif source.suffix.lower() == ".png":
                dimensions = check_png(source)
                if relative in EXPECTED_BOARDS:
                    require(dimensions == (1536, 1024), f"Unexpected art board size: {relative}")
                if relative.startswith("assets/game-huds/term-"):
                    require(dimensions == (960, 450), f"Unexpected HUD diagram size: {relative}")
                if relative.startswith("assets/technical-terms/"):
                    require(dimensions == (780, 440), f"Unexpected terminology diagram size: {relative}")
                png_count += 1
            elif source.suffix.lower() == ".html":
                check_atlas(source)
                atlas_count += 1
        print(f"Skill OK: {len(files)} allowed files, {link_count} local Markdown links, "
              f"{png_count} PNGs, {jpeg_count} JPEGs, {atlas_count} HTML atlases")
        if args.downloads:
            check_downloads(args.downloads.resolve(), files, root.name)
        if args.zip:
            check_zip(args.zip, files, root.name)
        print("Static structure and source checks completed. Antivirus scanning is separate.")
        return 0
    except (ValidationError, OSError, UnicodeError, zipfile.BadZipFile, KeyError, TypeError, IndexError, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
