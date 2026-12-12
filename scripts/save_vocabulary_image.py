"""Encode a generated vocabulary photograph to the site's documented format."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]

def save(source, target):
    destination = (ROOT / target).resolve()
    if not destination.is_relative_to(ROOT / "public/images"):
        raise ValueError("Output must be inside public/images")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        result = ImageOps.fit(ImageOps.exif_transpose(image).convert("RGB"), (2100, 900), method=Image.Resampling.LANCZOS)
        result.save(destination, "WEBP", quality=85, method=6)
    print(destination.name)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target")
    args = parser.parse_args()
    save(args.source, args.target)
