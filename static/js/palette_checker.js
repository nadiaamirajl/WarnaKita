const paletteInputs = document.getElementById("palette-inputs");
const addButton = document.getElementById("add-color");
function updateHex(input) {
  const label = input.parentElement.querySelector(".hex-label");
  if (label) label.textContent = input.value.toUpperCase();
}
if (paletteInputs) {
  paletteInputs.addEventListener("input", (event) => {
    if (event.target.matches('input[type="color"]')) updateHex(event.target);
  });
}
if (addButton && paletteInputs) {
  addButton.addEventListener("click", () => {
    const count = paletteInputs.querySelectorAll('input[type="color"]').length;
    if (count >= 6) return;
    const wrapper = document.createElement("div");
    wrapper.className = "palette-input";
    wrapper.innerHTML = `<input type="color" name="colors" value="#8B5CF6" aria-label="Choose a palette color"><span class="hex-label">#8B5CF6</span><button type="button" class="remove-color" aria-label="Remove color">×</button>`;
    paletteInputs.appendChild(wrapper);
    updateAddButton();
  });
  paletteInputs.addEventListener("click", (event) => {
    if (event.target.classList.contains("remove-color")) {
      event.target.parentElement.remove();
      updateAddButton();
    }
  });
}
function updateAddButton() {
  if (!addButton || !paletteInputs) return;
  const count = paletteInputs.querySelectorAll('input[type="color"]').length;
  addButton.disabled = count >= 6;
  addButton.textContent = count >= 6 ? "Maximum 6 colors" : "＋ Add color";
}
updateAddButton();
