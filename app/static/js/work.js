const film = document.querySelector("[data-film-picker]");

if (film) {
  const frames = [...film.querySelectorAll("[data-project]")];
  const prints = new Map(
    [...document.querySelectorAll("[data-preview]")].map((print) => [print.dataset.preview, print]),
  );
  const tray = document.getElementById("work-print");
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  let printing = null;

  film.addEventListener("click", (event) => {
    const frame = event.target.closest("[data-project]");
    if (!frame || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();

    const slug = frame.dataset.project;
    const next = prints.get(slug);
    if (!next.hidden) return;
    const previous = [...prints.values()].find((print) => !print.hidden);

    printing?.cancel();
    film.querySelector("[aria-current]")?.removeAttribute("aria-current");
    frame.setAttribute("aria-current", "true");
    previous.hidden = true;
    next.hidden = false;

    const url = new URL(location.href);
    url.searchParams.set("project", slug);
    history.replaceState(history.state, "", url);

    if (!reduceMotion.matches) {
      const leaving = previous.cloneNode(true);
      leaving.hidden = false;
      leaving.removeAttribute("id");
      leaving.querySelectorAll("[id]").forEach((element) => element.removeAttribute("id"));
      leaving.classList.add("print-leaving");
      leaving.inert = true;
      tray.append(leaving);
      const exit = leaving.animate(
        [{ opacity: 1, transform: "translate(0, 0)" }, { opacity: 0, transform: "translate(20px, 12px)" }],
        { duration: 105, easing: "ease-in" },
      );
      exit.finished.then(() => leaving.remove(), () => leaving.remove());
      printing = next.animate(
        [
          { opacity: 0, transform: "translateY(-38px) scale(.78, .32)" },
          { opacity: 1, transform: "translateY(0) scale(1)" },
        ],
        { duration: 420, delay: 80, fill: "backwards", easing: "cubic-bezier(.23, 1, .32, 1)" },
      );
    }

    if (matchMedia("(max-width: 800px)").matches && tray.getBoundingClientRect().top > innerHeight * .7) {
      document.querySelector(".print-station").scrollIntoView({ block: "start" });
    }
  });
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

document.querySelectorAll("[data-job-board]").forEach((board) => {
  const filter = board.querySelector("[data-job-status]");
  const columns = board.querySelectorAll("[data-job-column]");
  filter.addEventListener("change", () => {
    columns.forEach((column) => {
      column.hidden = filter.value !== "all" && column.dataset.jobColumn !== filter.value;
    });
  });
  filter.closest("label").hidden = false;
});

document.querySelectorAll(".film-strip").forEach((strip) => {
  const current = strip.querySelector("[aria-current]");
  if (!current) return;
  if (strip.scrollWidth > strip.clientWidth) {
    strip.scrollLeft = current.getBoundingClientRect().left - strip.getBoundingClientRect().left - 10;
  } else if (strip.hasAttribute("data-film-picker")) {
    const viewport = strip.closest(".film-navigation");
    const frame = current.getBoundingClientRect();
    const bounds = viewport.getBoundingClientRect();
    if (frame.bottom > bounds.bottom) viewport.scrollTop += frame.bottom - bounds.bottom + 12;
  }
});
