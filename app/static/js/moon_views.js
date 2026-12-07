const moon = document.querySelector(".moon-feature");
const tabList = moon.querySelector(".moon-tabs");
const tabs = [...tabList.querySelectorAll("button")];
const panels = tabs.map((tab) => document.getElementById(tab.getAttribute("aria-controls")));

function selectView(index, moveFocus = false) {
  moon.dataset.view = tabs[index].dataset.view;
  tabs.forEach((tab, tabIndex) => {
    const active = tabIndex === index;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    panels[tabIndex].setAttribute("aria-hidden", String(!active));
    panels[tabIndex].inert = !active;
  });
  if (moveFocus) tabs[index].focus();
}

tabList.setAttribute("role", "tablist");
tabs.forEach((tab, index) => {
  tab.setAttribute("role", "tab");
  panels[index].setAttribute("role", "tabpanel");
  panels[index].setAttribute("aria-labelledby", tab.id);
  tab.addEventListener("click", () => selectView(index));
  tab.addEventListener("keydown", (event) => {
    const targets = {
      ArrowLeft: (index - 1 + tabs.length) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1,
    };
    if (!Object.hasOwn(targets, event.key)) return;
    event.preventDefault();
    selectView(targets[event.key], true);
  });
});

selectView(0);
tabList.hidden = false;
