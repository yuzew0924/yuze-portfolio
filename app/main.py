from flask import Flask, abort, redirect, render_template, url_for

from app.photo_loader import add_previews, get_categories, get_images

app = Flask(__name__)

CATEGORY_LABELS = {
    "Urban": "Urban & Architecture",
    "Culture": "Culture & Landmarks",
    "Nature": "Nature & Wildlife",
    "Night": "Night Sky",
}

HERO_PHOTO = "Landscapes/000084040020.webp"
GALLERY_COVERS = (
    "Urban/DSC00164.webp",
    "Nature/000084040007.webp",
    "Aviation/DSC07441.webp",
    "People/DSC03230.webp",
)


@app.route('/')
def profile():
    images = get_images()
    by_path = {image["path"]: image for image in images}
    hero = by_path.get(HERO_PHOTO, images[0] if images else None)
    covers = [by_path[path] for path in GALLERY_COVERS if path in by_path]
    covers.extend(image for image in images[:4] if image not in covers)
    return render_template(
        'profile.html',
        gallery_entry={"covers": add_previews(covers[:4]), "count": len(images)},
        hero_image=add_previews([hero])[0] if hero else None,
    )


@app.route('/profile')
def legacy_profile():
    return redirect(url_for('profile'), code=301)


@app.route('/gallery/<category>')
def gallery(category):
    img_list = get_images()
    categories = get_categories(img_list)
    if category not in categories:
        abort(404)

    category_images = [image for image in img_list if image["category"] == category]
    return render_template(
        'gallery.html',
        categories=categories,
        category_labels=CATEGORY_LABELS,
        current_category=category,
        current_category_label=CATEGORY_LABELS.get(category, category),
        img_list=add_previews(category_images),
    )


@app.route('/gallery')
def gallery_all():
    img_list = get_images()
    categories = get_categories(img_list)
    return render_template(
        'gallery.html',
        categories=categories,
        category_labels=CATEGORY_LABELS,
        current_category='All Photos',
        current_category_label='All Photos',
        img_list=add_previews(img_list),
    )


if __name__ == '__main__':
    app.run()
