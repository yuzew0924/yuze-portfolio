const lightbox = document.querySelector(".lightbox");
const stage = lightbox.querySelector(".lightbox-stage");
const image = lightbox.querySelector(".lightbox-image");
const error = lightbox.querySelector(".lightbox-error");
const count = lightbox.querySelector(".lightbox-count");
const caption = lightbox.querySelector(".lightbox-caption");
const details = lightbox.querySelector(".lightbox-details");
const date = lightbox.querySelector(".lightbox-date");
const camera = lightbox.querySelector(".moon-camera");
const project = lightbox.querySelector(".lightbox-project");
const steps = [...lightbox.querySelectorAll(".lightbox-step")];

let photos = [];
let currentIndex = 0;
let touchStart = null;

function showPhoto(index) {
  if (index < 0 || index >= photos.length) return;
  const photo = photos[index];
  currentIndex = index;
  error.hidden = true;
  image.hidden = false;
  image.alt = photo.dataset.description;
  image.src = photo.dataset.fullSrc;
  caption.textContent = photo.dataset.description;
  date.textContent = photo.dataset.date;
  const isMoon = photo.hasAttribute("data-moon");
  camera.hidden = !isMoon;
  project.hidden = !isMoon;
  count.textContent = `${index + 1} / ${photos.length}`;
  for (const step of steps) {
    const nextIndex = index + Number(step.dataset.step);
    step.setAttribute("aria-disabled", String(nextIndex < 0 || nextIndex >= photos.length));
    step.hidden = photos.length < 2;
  }
}

function openPhoto(photo) {
  photos = [...document.querySelectorAll(".photo-open")];
  details.open = false;
  showPhoto(photos.indexOf(photo));
  photo.focus({ preventScroll: true });
  lightbox.showModal();
}

document.addEventListener("click", (event) => {
  const photo = event.target.closest(".photo-open");
  if (photo) openPhoto(photo);
});

steps.forEach((step) => {
  step.addEventListener("click", () => showPhoto(currentIndex + Number(step.dataset.step)));
});
lightbox.addEventListener("keydown", (event) => {
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  event.preventDefault();
  showPhoto(currentIndex + (event.key === "ArrowLeft" ? -1 : 1));
});
lightbox.querySelector(".lightbox-close").addEventListener("click", () => lightbox.close());
stage.addEventListener("click", (event) => {
  if (event.target === stage) lightbox.close();
});
image.addEventListener("error", () => {
  if (!lightbox.open) return;
  image.hidden = true;
  error.hidden = false;
});
lightbox.addEventListener("close", () => {
  image.removeAttribute("src");
  const url = new URL(location.href);
  if (url.searchParams.has("photo")) {
    url.searchParams.delete("photo");
    history.replaceState(history.state, "", url);
  }
});

stage.addEventListener("touchstart", (event) => {
  touchStart = event.touches.length === 1 ? event.touches[0] : null;
}, { passive: true });
stage.addEventListener("touchend", (event) => {
  if (!touchStart) return;
  const touch = event.changedTouches[0];
  const dx = touch.clientX - touchStart.clientX;
  const dy = touch.clientY - touchStart.clientY;
  touchStart = null;
  if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.4) {
    showPhoto(currentIndex + (dx < 0 ? 1 : -1));
  }
}, { passive: true });
stage.addEventListener("touchcancel", () => { touchStart = null; });

const requestedPhoto = new URLSearchParams(location.search).get("photo");
if (requestedPhoto) {
  const photo = [...document.querySelectorAll("[data-photo-id]")]
    .find((button) => button.dataset.photoId === requestedPhoto);
  if (photo) {
    photo.scrollIntoView({ block: "center" });
    openPhoto(photo);
  }
}

const grid = document.getElementById("album-grid");
let pending = false;
document.querySelector(".album-pagination")?.addEventListener("click", async (event) => {
  const link = event.target.closest("[data-load-more]");
  if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  if (pending) return;
  pending = true;
  link.setAttribute("aria-busy", "true");
  try {
    const response = await fetch(link.href);
    if (!response.ok) throw new Error("Could not load photos");
    const page = new DOMParser().parseFromString(await response.text(), "text/html");
    const newPhotos = [...page.querySelectorAll("#album-grid .photo-open")].slice(grid.children.length);
    if (!newPhotos.length) throw new Error("No additional photos");
    grid.append(...newPhotos);
    history.replaceState(history.state, "", link.href);
    const next = page.querySelector("[data-load-more]");
    const status = document.querySelector(".album-pagination [role='status']");
    status.textContent = page.querySelector(".album-pagination [role='status']").textContent;
    if (next) link.href = next.href;
    else link.remove();
    newPhotos[0].focus({ preventScroll: true });
  } catch {
    // The link also works as a normal paginated page.
    location.assign(link.href);
  } finally {
    pending = false;
    link.removeAttribute("aria-busy");
  }
});
