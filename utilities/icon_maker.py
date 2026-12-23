#!/usr/bin/env python3
"""
Icon maker utility for StarblitzAssault
Converts a PNG image to Windows (.ico) and Mac (.icns) format icons
"""

import io
import struct
import sys
import tempfile
import subprocess
from pathlib import Path

import pygame

def find_project_root() -> Path:
    """Find the project root directory (where starblitz-icon.png is located)"""
    current_dir = Path(__file__).parent.absolute()
    root_dir = current_dir.parent

    if not (root_dir / "starblitz-icon.png").exists():
        print("Error: starblitz-icon.png not found in the project root directory")
        sys.exit(1)

    return root_dir

def create_windows_icon(source_path: Path, output_path: Path) -> None:
    """Create Windows .ico file from PNG"""
    print(f"Creating Windows icon (.ico) from {source_path}")

    image = pygame.image.load(str(source_path))
    sizes = (16, 32, 48, 64, 128, 256)
    # ICO stores a six-byte header, one directory entry per size, then PNG data.
    entry = struct.Struct("<BBBBHHII")
    directory = bytearray(struct.pack("<HHH", 0, 1, len(sizes)))
    offset = len(directory) + entry.size * len(sizes)
    payload = bytearray()
    for size in sizes:
        buffer = io.BytesIO()
        pygame.image.save(pygame.transform.smoothscale(image, (size, size)), buffer, "icon.png")
        png = buffer.getvalue()
        # ICO uses zero for a 256-pixel dimension.
        dimension = 0 if size == 256 else size
        directory.extend(entry.pack(dimension, dimension, 0, 0, 1, 32, len(png), offset))
        payload.extend(png)
        offset += len(png)
    output_path.write_bytes(directory + payload)


def create_mac_icon(source_path: Path, output_path: Path) -> None:
    """Create a macOS icon using iconutil."""
    image = pygame.image.load(str(source_path))
    with tempfile.TemporaryDirectory() as temp_dir:
        iconset = Path(temp_dir) / "icon.iconset"
        iconset.mkdir()
        for size in (16, 32, 128, 256, 512):
            for scale, suffix in ((1, ""), (2, "@2x")):
                pixels = size * scale
                resized = pygame.transform.smoothscale(image, (pixels, pixels))
                filename = iconset / f"icon_{size}x{size}{suffix}.png"
                pygame.image.save(resized, str(filename))
        subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(output_path)], check=True)


def main():
    """Main function to create icons"""
    root_dir = find_project_root()
    source_png = root_dir / "starblitz-icon.png"

    # Output paths
    windows_icon_path = root_dir / "starblitz-icon.ico"
    mac_icon_path = root_dir / "starblitz-icon.icns"

    # Create icons
    create_windows_icon(source_png, windows_icon_path)
    print(f"Windows icon: {windows_icon_path}")
    if sys.platform == "darwin":
        create_mac_icon(source_png, mac_icon_path)
        print(f"Mac icon: {mac_icon_path}")


if __name__ == "__main__":
    main()
