const modeControl = document.querySelector(".home-mode");
const modeButtons = [...modeControl.querySelectorAll("button")];
const modeContent = document.querySelectorAll("[data-home-view]");

function setHomeMode(mode) {
  document.body.dataset.mode = mode;
  modeButtons.forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.mode === mode));
  });
  modeContent.forEach((element) => {
    element.hidden = element.dataset.homeView !== mode;
  });
}

modeButtons.forEach((button) => {
  button.addEventListener("click", () => setHomeMode(button.dataset.mode));
});
modeControl.hidden = false;
