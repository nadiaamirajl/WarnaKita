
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
