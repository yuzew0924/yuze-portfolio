const lightbox = document.querySelector(".lightbox");
const lightboxImage = lightbox.querySelector(".lightbox-image");
const closeButton = lightbox.querySelector(".lightbox-close");
const count = lightbox.querySelector(".lightbox-count");
const errorMessage = lightbox.querySelector(".lightbox-error");
const stepButtons = [...lightbox.querySelectorAll(".lightbox-step")];
const photos = [...document.querySelectorAll(".photo-open")];

let currentIndex = 0;

function showPhoto(index) {
  if (index < 0 || index >= photos.length) return;
  currentIndex = index;
  const photo = photos[index];

  errorMessage.hidden = true;
  lightboxImage.hidden = false;
  lightboxImage.alt = photo.dataset.description;
  lightboxImage.src = photo.dataset.fullSrc;
  count.textContent = `${index + 1} / ${photos.length}`;

  for (const button of stepButtons) {
    const nextIndex = index + Number(button.dataset.step);
    button.setAttribute("aria-disabled", String(nextIndex < 0 || nextIndex >= photos.length));
    button.hidden = photos.length < 2;
  }
}

photos.forEach((button, index) => {
  button.addEventListener("click", () => {
    showPhoto(index);
    // Focus the trigger so the native dialog can restore it after closing.
    button.focus({ preventScroll: true });
    lightbox.showModal();
  });
});

stepButtons.forEach((button) => {
  button.addEventListener("click", () => showPhoto(currentIndex + Number(button.dataset.step)));
});

lightbox.addEventListener("keydown", (event) => {
  const steps = { ArrowLeft: -1, ArrowRight: 1 };
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  event.preventDefault();
  showPhoto(currentIndex + steps[event.key]);
});

closeButton.addEventListener("click", () => lightbox.close());
lightbox.addEventListener("click", (event) => {
  if (event.target === lightbox || event.target.classList.contains("lightbox-stage")) {
    lightbox.close();
  }
});
lightboxImage.addEventListener("error", () => {
  if (!lightbox.open) return;
  lightboxImage.hidden = true;
  errorMessage.hidden = false;
});
lightbox.addEventListener("close", () => {
  if (!lightbox.open) lightboxImage.removeAttribute("src");
});
