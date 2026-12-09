import json
from datetime import datetime
from pathlib import Path
from random import shuffle

from PIL import Image

from app.photo_descriptions import PHOTO_DESCRIPTIONS


IMAGE_DIR = Path(__file__).resolve().parent / "static" / "images"
PREVIEW_WIDTHS = (360, 720)
PREVIEW_DIRECTORY = "_previews"
PHOTO_MANIFEST = IMAGE_DIR / "photos.json"
WEB_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
DEFAULT_CATEGORY = "Uncategorized"
EXTENSION_PRIORITY = {
    ".webp": 0,
    ".jpg": 1,
    ".jpeg": 1,
    ".png": 2,
    ".gif": 3,
}


def load_photo_manifest():
    if not PHOTO_MANIFEST.exists():
        return {}

    try:
        with PHOTO_MANIFEST.open(encoding="utf-8") as manifest_file:
            return json.load(manifest_file).get("photos", {})
    except (OSError, json.JSONDecodeError):
        return {}


def get_images():
    image_candidates = {}
    photo_manifest = load_photo_manifest()

    for image_path in IMAGE_DIR.rglob("*"):
        relative_path = image_path.relative_to(IMAGE_DIR)
        if relative_path.parts[0] == PREVIEW_DIRECTORY:
            continue
        if not image_path.is_file():
            continue

        extension = image_path.suffix.lower()
        if extension not in WEB_IMAGE_EXTENSIONS:
            continue

        modified_time = image_path.stat().st_mtime
        manifest_data = photo_manifest.get(relative_path.as_posix(), {})
        category = relative_path.parts[0] if len(relative_path.parts) > 1 else DEFAULT_CATEGORY
        dedupe_key = relative_path.with_suffix("").as_posix().lower()
        image = {
            "filename": image_path.name,
            "path": relative_path.as_posix(),
            "category": category,
            "description": PHOTO_DESCRIPTIONS.get(relative_path.as_posix()),
            "date": manifest_data.get(
                "date", datetime.fromtimestamp(modified_time).strftime("%Y-%m-%d")
            ),
            "sort_key": manifest_data.get("sort_key", modified_time),
            "extension_priority": EXTENSION_PRIORITY[extension],
        }

        existing_image = image_candidates.get(dedupe_key)
        if (
            existing_image is None
            or image["extension_priority"] < existing_image["extension_priority"]
        ):
            image_candidates[dedupe_key] = image

    images = image_candidates.values()
    return sorted(images, key=lambda image: (-image["sort_key"], image["path"]))


def get_categories(images):
    return sorted({image["category"] for image in images})


def preview_path(photo_path, width):
    return Path(PREVIEW_DIRECTORY, str(width), photo_path).with_suffix(".webp")


def add_previews(images):
    for image in images:
        image["previews"] = {
            width: path.as_posix()
            for width in PREVIEW_WIDTHS
            if (IMAGE_DIR / (path := preview_path(image["path"], width))).is_file()
        }
    return images


def random_landscape_photo():
    photos = get_images()
    shuffle(photos)
    for photo in photos:
        try:
            with Image.open(IMAGE_DIR / photo["path"]) as image:
                width, height = image.size
                if image.getexif().get(274) in (5, 6, 7, 8):
                    width, height = height, width
        except (OSError, ValueError):
            continue
        if width > height:
            return add_previews([photo])[0]
    return None
