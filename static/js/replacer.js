const MAX_SIZE_BYTES = 5 * 1024 * 1024; // 5 MB

const upload = document.getElementById("image-upload");
const beforePreview = document.getElementById("before-preview");
const afterPreview = document.getElementById("after-preview");
const resultActions = document.getElementById("result-actions");

if (upload) {
  upload.addEventListener("change", () => {
    const file = upload.files[0];
    if (!file) return;

    if (file.size > MAX_SIZE_BYTES) {
      alert("Ukuran gambar melebihi 5 MB. Pilih gambar yang lebih kecil.");
      upload.value = "";
      return;
    }

    const url = URL.createObjectURL(file);
    beforePreview.innerHTML = `<img src="${url}" alt="Original image preview">`;
    afterPreview.innerHTML = `<div class="empty-preview"><span>⇄</span><small>Klik "Replace color" untuk memproses</small></div>`;

    if (resultActions) {
      resultActions.style.display = "none";
    }
  });
}

const oldColor = document.getElementById("old-color");
const newColor = document.getElementById("new-color");
oldColor?.addEventListener("input", () => {
  document.getElementById("old-hex").textContent = oldColor.value.toUpperCase();
});
newColor?.addEventListener("input", () => {
  document.getElementById("new-hex").textContent = newColor.value.toUpperCase();
});

const tolerance = document.getElementById("tolerance");
tolerance?.addEventListener("input", () => {
  document.getElementById("tolerance-value").textContent = tolerance.value;
});