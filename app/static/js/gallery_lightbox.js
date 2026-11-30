const lightbox = document.querySelector(".lightbox");
const lightboxImage = lightbox.querySelector(".lightbox-image");
const closeButton = lightbox.querySelector(".lightbox-close");

document.querySelectorAll(".photo-open").forEach((button) => {
  button.addEventListener("click", () => {
    const photo = button.querySelector("img");
    lightboxImage.src = photo.currentSrc || photo.src;
    lightboxImage.alt = photo.alt;
    // Safari does not focus buttons on pointer click. Focus before opening
    // so the dialog can return focus to the photo upon closing.
    button.focus({ preventScroll: true });
    lightbox.showModal();
  });
});

closeButton.addEventListener("click", () => lightbox.close());
lightbox.addEventListener("click", (event) => {
  if (event.target === lightbox) lightbox.close();
});
lightbox.addEventListener("close", () => {
  if (!lightbox.open) lightboxImage.removeAttribute("src");
});
