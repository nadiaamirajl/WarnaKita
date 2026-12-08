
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

// 4. MEMPERBARUI TOMBOL HAPUS
// ========================================

function updateRemoveButtons() {

    if (!paletteInputs) return;

    const count = getColorCount();

    const removeButtons = paletteInputs.querySelectorAll(
        ".remove-color"
    );

    removeButtons.forEach((button) => {

        // Tidak boleh menghapus apabila tinggal 2 warna
        button.disabled = count <= 2;

    });

}

// 5. MENAMBAHKAN WARNA
// ========================================

if (addButton && paletteInputs) {

    addButton.addEventListener("click", () => {

        const count = getColorCount();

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
        updateRemoveButtons();

    });

    // ========================================
    // 6. MENGHAPUS WARNA
    // ========================================

    paletteInputs.addEventListener("click", (event) => {

        const removeButton = event.target.closest(".remove-color");

        if (!removeButton) return;

        if (getColorCount() <= 2) return;

        removeButton.parentElement.remove();

        updateAddButton();
        updateRemoveButtons();

    });


    // ========================================
    // 7. MEMPERBARUI LABEL KETIKA WARNA BERUBAH
    // ========================================

    paletteInputs.addEventListener("input", (event) => {

        if (event.target.matches('input[type="color"]')) {

            updateHex(event.target);

        }

    });

}

// 8. KONDISI AWAL
// ========================================

updateAddButton();
updateRemoveButtons();