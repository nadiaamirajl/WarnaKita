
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