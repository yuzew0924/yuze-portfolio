from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

from app.photo_loader import add_previews, get_categories, get_images
from app.projects import PROJECTS, SCHEDULES

app = Flask(__name__)

COVER_PATHS = {
    "Night": "Night/DSC06874.webp",
    "Nature": "Nature/000084040007.webp",
    "Urban": "Urban/DSC00164.webp",
    "Aviation": "Aviation/DSC07441.webp",
    "People": "People/DSC03230.webp",
}
MOON_PHOTO = COVER_PATHS["Night"]
MOON_SLUG = Path(MOON_PHOTO).stem
ABOUT_PHOTO = "Culture/DSC00266.webp"
PAGE_SIZE = 16
WORK_FRAME_PATHS = {
    "calendar-agent": "Urban/DSC00164.webp",
    "uw-major-advisor": "Culture/DSC00266.webp",
    "jobfolio": "Aviation/DSC07441.webp",
    "lunar-phase-classification": MOON_PHOTO,
    "heart-disease-analysis": "Landscapes/000084040020.webp",
}

WORK_FILM_PHOTOS = (
    ("Nature", COVER_PATHS["Nature"]),
    ("People", COVER_PATHS["People"]),
    ("Night Sky", "Night/DSC07185.webp"),
)


def find_photo(path):
    image = next((image for image in get_images() if image["path"] == path), None)
    return add_previews([image])[0] if image else None


@app.route("/")
def profile():
    if request.args.get("mode") == "photography":
        if request.args.get("photo") == "moon":
            return redirect(url_for("album", category="night", photo=MOON_SLUG))
        return redirect(url_for("photography"))
    if request.args.get("mode") == "tech":
        return redirect(url_for("profile"))
    selected = request.args.get("project", "calendar-agent")
    if selected not in PROJECTS:
        selected = "calendar-agent"
    images = {image["path"]: image for image in get_images()}
    frames = {slug: images[path] for slug, path in WORK_FRAME_PATHS.items() if path in images}
    add_previews(frames.values())
    film_photos = [
        {"label": label, "photo": images[path]}
        for label, path in WORK_FILM_PHOTOS if path in images
    ]
    add_previews(entry["photo"] for entry in film_photos)
    return render_template(
        "profile.html", projects=PROJECTS, selected=selected, frame_photos=frames,
        film_photos=film_photos,
        schedules=SCHEDULES, moon_photo=frames.get("lunar-phase-classification"),
    )


@app.route("/work/lunar-phase", defaults={"slug": "lunar-phase-classification"})
@app.route("/work/<slug>")
def project(slug):
    if slug not in PROJECTS:
        abort(404)
    if slug == "lunar-phase-classification" and request.path != "/work/lunar-phase":
        return redirect(url_for("project", slug=slug), code=301)
    return render_template(
        "project.html", project=PROJECTS[slug], projects=PROJECTS, slug=slug,
        schedules=SCHEDULES, moon_photo=find_photo(MOON_PHOTO),
    )


@app.route("/about")
def about():
    return render_template("about.html", about_photo=find_photo(ABOUT_PHOTO))


@app.route("/photography")
def photography():
    images = get_images()
    by_path = {image["path"]: image for image in images}
    covers = {}
    for category, path in COVER_PATHS.items():
        cover = by_path.get(path) or next((image for image in images if image["category"] == category), None)
        if cover:
            covers[category] = add_previews([cover])[0]
    return render_template("photography.html", covers=covers, moon_photo=covers.get("Night"))


@app.route("/photography/<category>")
def album(category):
    images = get_images()
    available = {name.lower(): name for name in get_categories(images)}
    if category not in available and category != "all":
        abort(404)

    category_name = available.get(category, "All photos")
    photos = [image for image in images if category == "all" or image["category"] == category_name]
    if category == "night":
        photos.sort(key=lambda image: image["path"] != MOON_PHOTO)

    page = max(1, request.args.get("page", 1, type=int))
    visible_count = page * PAGE_SIZE
    requested_photo = request.args.get("photo")
    if requested_photo:
        for index, image in enumerate(photos):
            if Path(image["filename"]).stem == requested_photo:
                visible_count = max(visible_count, (index // PAGE_SIZE + 1) * PAGE_SIZE)
                break

    nav_categories = list(dict.fromkeys([*COVER_PATHS, *available.values()]))
    return render_template(
        "gallery.html",
        category=category,
        category_name=category_name,
        categories=[name for name in nav_categories if name.lower() in available],
        photos=add_previews(photos[:visible_count]),
        photo_count=len(photos),
        next_page=visible_count // PAGE_SIZE + 1 if visible_count < len(photos) else None,
        moon_path=MOON_PHOTO,
    )


@app.route("/profile")
def legacy_profile():
    return redirect(url_for("profile"), code=301)


@app.route("/gallery")
@app.route("/gallery/<category>")
def legacy_gallery(category="all"):
    return redirect(url_for("album", category=category.lower(), **request.args.to_dict()), code=301)


if __name__ == "__main__":
    app.run()
