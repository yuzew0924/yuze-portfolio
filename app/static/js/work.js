const picker = document.querySelector(".work-picker");

if (picker) {
  const buttons = [...picker.querySelectorAll("[data-project]")];
  const previews = document.querySelectorAll("[data-preview]");

  function selectProject(slug) {
    buttons.forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.project === slug));
    });
    previews.forEach((preview) => { preview.hidden = preview.dataset.preview !== slug; });
  }

  picker.addEventListener("click", (event) => {
    const button = event.target.closest("[data-project]");
    if (button) selectProject(button.dataset.project);
  });
  selectProject(buttons[0].dataset.project);
  picker.hidden = false;
}

document.querySelectorAll(".option-group").forEach((controls) => {
  const buttons = [...controls.querySelectorAll("[data-option]")];
  const samples = controls.parentElement.querySelectorAll("[data-schedule]");
  function setSchedule(option) {
    buttons.forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.option === option));
    });
    samples.forEach((sample) => { sample.hidden = sample.dataset.schedule !== option; });
  }
  controls.addEventListener("click", (event) => {
    const button = event.target.closest("[data-option]");
    if (button) setSchedule(button.dataset.option);
  });
  setSchedule("0");
  controls.hidden = false;
});

document.querySelectorAll("[data-citation]").forEach((link) => {
  link.addEventListener("click", (event) => {
    const source = document.querySelector(link.hash);
    event.preventDefault();
    source.open = true;
    source.querySelector("summary").focus();
  });
});
