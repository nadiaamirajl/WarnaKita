
const paletteInputs = document.getElementById("palette-inputs");

const addButton = document.getElementById("add-color");


function updateHex(input) {

  const label = input.parentElement.querySelector(".hex-label");

  if (label) {
    label.textContent = input.value.toUpperCase();
  }

}


// Memperbarui kode HEX ketika warna berubah

if (paletteInputs) {

  paletteInputs.addEventListener("input", (event) => {

    if (event.target.matches('input[type="color"]')) {

      updateHex(event.target);

    }

  });

}


// Menambahkan warna baru

if (addButton && paletteInputs) {

  addButton.addEventListener("click", () => {

    const count = paletteInputs.querySelectorAll('input[type="color"]').length;

    if (count >= 6) return;

    const wrapper = document.createElement("div");

    wrapper.className = "palette-input";

    wrapper.innerHTML = `
      <input
        type="color"
        name="colors"
        value="#8B5CF6"
        aria-label="Pilih warna palet"
      >

      <span class="hex-label">#8B5CF6</span>

      <button
        type="button"
        class="remove-color"
        aria-label="Hapus warna"
      >
        ×
      </button>
    `;

    paletteInputs.appendChild(wrapper);

    updateAddButton();

  });


  // Menghapus warna

  paletteInputs.addEventListener("click", (event) => {

    if (event.target.classList.contains("remove-color")) {

      event.target.parentElement.remove();

      updateAddButton();

    }

  });

}


// Memperbarui tombol tambah warna

function updateAddButton() {

  if (!addButton || !paletteInputs) return;

  const count = paletteInputs.querySelectorAll('input[type="color"]').length;

  addButton.disabled = count >= 6;

  addButton.textContent = count >= 6
    ? "Maksimal 6 warna"
    : "＋ Tambah warna";

}

updateAddButton();
