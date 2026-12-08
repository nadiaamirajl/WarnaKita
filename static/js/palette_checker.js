
const paletteInputs = document.getElementById("palette-inputs");

const addButton = document.getElementById("add-color");


function updateHex(input) {

  const label = input.parentElement.querySelector(".hex-label");

  if (label) {
    label.textContent = input.value.toUpperCase();
  }

}

// 2. MENGHITUNG JUMLAH WARNA
// ========================================

function getColorCount() {

    if (!paletteInputs) return 0;

    return paletteInputs.querySelectorAll(
        'input[type="color"]'
    ).length;

}

// 3. MEMPERBARUI TOMBOL TAMBAH
// ========================================

function updateAddButton() {

    if (!addButton || !paletteInputs) return;

    const count = getColorCount();

    addButton.disabled = count >= 6;

    addButton.textContent = count >= 6
        ? "Maksimal 6 warna"
        : "＋ Tambah warna";

}
