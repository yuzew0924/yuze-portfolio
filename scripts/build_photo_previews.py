"""Generate responsive WebP previews for the published photo library."""

import sys
from pathlib import Path

from PIL import Image, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.photo_loader import IMAGE_DIR, PREVIEW_WIDTHS, get_images, preview_path


def main():
    generated = 0
    for photo in get_images():
        source = IMAGE_DIR / photo["path"]
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened)
            for width in PREVIEW_WIDTHS:
                destination = IMAGE_DIR / preview_path(photo["path"], width)
                if destination.exists() and destination.stat().st_mtime >= source.stat().st_mtime:
                    continue
                if image.width < width:
                    continue
                height = max(1, round(image.height * width / image.width))
                resized = image.resize((width, height), Image.Resampling.LANCZOS)
                destination.parent.mkdir(parents=True, exist_ok=True)
                resized.save(destination, "WEBP", quality=75)
                generated += 1
    print(f"Generated {generated} photo previews.")


if __name__ == "__main__":
    main()
