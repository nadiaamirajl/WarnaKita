const upload = document.getElementById("image-upload");
if (upload) {
  upload.addEventListener("change", () => {
    const file = upload.files[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    document.getElementById("before-preview").innerHTML = `<img src="${url}" alt="Original image preview">`;
    document.getElementById("after-preview").innerHTML = `<img src="${url}" alt="Image preview before color replacement">`;
  });
}
const oldColor = document.getElementById("old-color");
const newColor = document.getElementById("new-color");
oldColor?.addEventListener("input", () => document.getElementById("old-hex").textContent = oldColor.value.toUpperCase());
newColor?.addEventListener("input", () => document.getElementById("new-hex").textContent = newColor.value.toUpperCase());
const tolerance = document.getElementById("tolerance");
tolerance?.addEventListener("input", () => document.getElementById("tolerance-value").textContent = tolerance.value);
