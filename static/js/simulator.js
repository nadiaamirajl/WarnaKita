const upload = document.getElementById("image-upload");
if (upload) {
  upload.addEventListener("change", () => {
    const file = upload.files[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    const preview = document.getElementById("original-preview");
    preview.innerHTML = `<img src="${url}" alt="Original image preview">`;
  });
}
