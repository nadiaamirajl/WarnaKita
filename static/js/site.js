
const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".main-nav");

if (navToggle && nav) {

  navToggle.addEventListener("click", () => {

    const open = nav.classList.toggle("is-open");

    navToggle.setAttribute("aria-expanded", String(open));

  });

}


// Tombol salin kode warna

document.querySelectorAll("[data-copy-target]").forEach((button) => {

  button.addEventListener("click", async () => {

    const target = document.getElementById(button.dataset.copyTarget);

    if (!target) return;

    try {

      await navigator.clipboard.writeText(target.textContent.trim());

      button.textContent = "Tersalin!";

      setTimeout(() => {
        button.textContent = "Salin";
      }, 1200);

    } catch (_) {

      button.textContent = "Pilih teks untuk menyalin";

    }

  });

});

// Tab panduan penggunaan di halaman Home
const guideTabs = document.querySelector('.guide-tabs');

if (guideTabs) {
  const tabs = Array.from(guideTabs.querySelectorAll('[data-guide]'));
  const panels = Array.from(document.querySelectorAll('[data-guide-panel]'));

  function selectGuide(key) {
    tabs.forEach((tab) => {
      const active = tab.dataset.guide === key;
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
    });
    panels.forEach((panel) => {
      panel.hidden = panel.dataset.guidePanel !== key;
    });
  }

  guideTabs.setAttribute('role', 'tablist');
  tabs.forEach((tab, index) => {
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', 'guide-' + tab.dataset.guide);
    tab.addEventListener('click', () => selectGuide(tab.dataset.guide));
    tab.addEventListener('keydown', (event) => {
      let next = index;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectGuide(tabs[next].dataset.guide);
      tabs[next].focus();
    });
  });
  panels.forEach((panel) => {
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', 'tab-' + panel.dataset.guidePanel);
  });
  selectGuide(tabs[0].dataset.guide);
  guideTabs.hidden = false;
}
