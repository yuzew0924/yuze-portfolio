from pathlib import Path
from random import choice

from flask import Flask, abort, redirect, render_template, request, url_for

from app.photo_loader import add_previews, get_categories, get_images, random_landscape_photo
from app.projects import PROJECTS, SCHEDULES

app = Flask(__name__)

FEATURED_ALBUMS = ("Night", "Nature", "Urban", "Aviation", "People")
MOON_PHOTO = "Night/DSC06874.webp"
MOON_SLUG = Path(MOON_PHOTO).stem
PAGE_SIZE = 16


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
    selected = request.args.get("project")
    if selected in PROJECTS:
        return redirect(url_for("project", slug=selected))
    response = app.make_response(render_template(
        "profile.html", entries=PROJECTS.items(), featured_photo=random_landscape_photo(),
    ))
    response.cache_control.no_store = True
    return response


@app.route("/research")
def research():
    return render_template(
        "work_index.html", title="Research",
        description="Experiments in computer vision and applied machine learning.",
        entries=((slug, project) for slug, project in PROJECTS.items() if project.get("field")),
    )


@app.route("/projects")
def projects():
    return render_template(
        "work_index.html", title="Projects",
        description="Software projects, technical notes, and demos.",
        entries=PROJECTS.items(),
    )


@app.route("/work/<slug>")
def project(slug):
    project = PROJECTS.get(slug)
    if project is None:
        abort(404)
    return render_template(
        "project.html", slug=slug, project=project, schedules=SCHEDULES,
        moon_photo=find_photo(MOON_PHOTO) if slug == "lunar-phase-classification" else None,
    )


@app.route("/work/lunar-phase")
def legacy_lunar_project():
    return redirect(url_for("project", slug="lunar-phase-classification"), code=301)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/photography")
def photography():
    by_category = {}
    for image in get_images():
        by_category.setdefault(image["category"], []).append(image)

    covers = {
        name: choice(by_category[name])
        for name in dict.fromkeys([*FEATURED_ALBUMS, *sorted(by_category)])
        if name in by_category
    }
    add_previews(covers.values())
    response = app.make_response(render_template("photography.html", covers=covers))
    response.cache_control.no_store = True
    return response


@app.route("/photography/<category>")
def album(category):
    images = get_images()
    available = {name.lower(): name for name in get_categories(images)}
    if category not in available and category != "all":
        abort(404)

    category_name = available.get(category, "All photos")
    photos = [image for image in images if category == "all" or image["category"] == category_name]
    order = request.args.get("sort")
    if order == "oldest":
        photos.sort(key=lambda image: (image["sort_key"], image["path"]))
    elif category == "night" and order != "newest":
        photos.sort(key=lambda image: image["path"] != MOON_PHOTO)

    page = max(1, request.args.get("page", 1, type=int))
    visible_count = page * PAGE_SIZE
    requested_photo = request.args.get("photo")
    if requested_photo:
        for index, image in enumerate(photos):
            if Path(image["filename"]).stem == requested_photo:
                visible_count = max(visible_count, (index // PAGE_SIZE + 1) * PAGE_SIZE)
                break

    nav_categories = list(dict.fromkeys([*FEATURED_ALBUMS, *available.values()]))
    return render_template(
        "gallery.html",
        category=category,
        category_name=category_name,
        categories=[name for name in nav_categories if name.lower() in available],
        photos=add_previews(photos[:visible_count]),
        photo_count=len(photos),
        order=order,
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
