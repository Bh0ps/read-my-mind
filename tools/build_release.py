"""Package the shared skill and standalone visual atlases for GitHub Releases."""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
from pathlib import Path
import zipfile


def standalone_gallery(assets: Path, destination: Path, name: str) -> Path:
    """Embed the exact assets from the portable folder once in the offline edition."""
    source = (assets / name).read_text(encoding="utf-8")
    visited = set()

    def embed(match):
        relative = match[1]
        if relative in visited:
            raise ValueError(f"{name} references {relative} more than once")
        visited.add(relative)
        picture = assets / relative
        mime = "image/png" if picture.suffix == ".png" else "image/jpeg"
        content = base64.b64encode(picture.read_bytes()).decode("ascii")
        return f'"data:{mime};base64,{content}"'

    content = re.sub(r'"((?:game-huds|design-clinic)/[a-z0-9-]+[.](?:png|jpg))"', embed, source)
    if not visited:
        raise ValueError(f"No pictures found in {name}")
    target = destination / name
    target.write_text(content, encoding="utf-8", newline="\n")
    return target


def standalone_studio(studio: Path, destination: Path) -> Path:
    """Keep the original video and audio comparisons out of the installation."""
    target = destination / "production-lab.html"
    source = (studio / target.name).read_text(encoding="utf-8")
    media = {".png": "image/png", ".mp4": "video/mp4", ".wav": "audio/wav"}
    paths = [*studio.glob("*.mp4"), *studio.glob("*.wav"),
             *(studio.parent / "images" / "field-notes").glob("*.png")]
    if len(paths) != 15:
        raise ValueError(f"Expected 15 lab assets, found {len(paths)}")
    for path in sorted(paths):
        relative = "../images/field-notes/" + path.name if path.suffix == ".png" else path.name
        if source.count(f'"{relative}"') != 1:
            raise ValueError(f"Expected exactly one lab reference to {relative}")
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        source = source.replace(f'"{relative}"', f'"data:{media[path.suffix]};base64,{encoded}"', 1)
    target.write_text(source, encoding="utf-8", newline="\n")
    return target


def build(skill: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    assets = skill / "assets"
    archive = destination / "read-my-mind.zip"

    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for source in sorted(skill.rglob("*")):
            if source.is_file():
                name = f"read-my-mind/{source.relative_to(skill).as_posix()}"
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0))
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, source.read_bytes(), compresslevel=6)

    # The source gallery uses local PNG files; the download embeds each image
    # once and creates a reusable browser-local object URL for cropped views.
    art = (assets / "game-art-style-atlas.html").read_text(encoding="utf-8")
    for image_path in sorted((assets / "art-styles").glob("board-*.png")):
        relative = f"art-styles/{image_path.name}"
        if art.count(relative) != 1:
            raise ValueError(f"Expected a single reference to {relative}")
        encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
        art = art.replace(relative, f"data:image/png;base64,{encoded}", 1)

    marker = "    const ENTRIES = "
    if art.count(marker) != 1:
        raise ValueError("Game atlas entry marker missing")
    image_setup = """    for (const board of BOARDS) {
      const binary = atob(board.path.substring('data:image/png;base64,'.length));
      const bytes = new Uint8Array(binary.length);
      for (let i=0; i<binary.length; i++) bytes[i] = binary.charCodeAt(i);
      board.path = URL.createObjectURL(new Blob([bytes], {type:'image/png'}));
    }
"""
    art = art.replace(marker, image_setup + marker, 1)
    art_download = destination / "game-art-style-atlas.html"
    art_download.write_text(art, encoding="utf-8", newline="\n")

    ui_download = destination / "ui-style-atlas.html"
    ui_download.write_bytes((assets / ui_download.name).read_bytes())

    hud_download = standalone_gallery(assets, destination, "game-hud-atlas.html")
    clinic_download = standalone_gallery(assets, destination, "design-clinic.html")

    glossary = (assets / "visual-terminology-atlas.html").read_text(encoding="utf-8")
    for image_path in sorted((assets / "technical-terms").glob("*.png")):
        relative = f'technical-terms/{image_path.name}'
        if glossary.count(f'"{relative}"') != 1:
            raise ValueError(f"Expected a single reference to {relative}")
        encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
        glossary = glossary.replace(f'"{relative}"', f'"data:image/png;base64,{encoded}"', 1)
    glossary_download = destination / "visual-terminology-atlas.html"
    glossary_download.write_text(glossary, encoding="utf-8", newline="\n")

    studio_download = standalone_studio(skill.parent / "docs" / "studio", destination)
    entries = [archive, art_download, ui_download, hud_download, glossary_download, clinic_download, studio_download]
    checksums = [f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}" for file in entries]
    (destination / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n", encoding="ascii")
    for file in entries:
        print(f"Built {file.name} ({file.stat().st_size:,} bytes)")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=root / "dist")
    args = parser.parse_args()
    build(root / "read-my-mind", args.output_dir.resolve())


if __name__ == "__main__":
    main()
