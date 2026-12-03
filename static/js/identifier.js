const upload = document.getElementById("image-upload");
const canvas = document.getElementById("identifier-canvas");
const stage = document.getElementById("identifier-stage");
const empty = document.getElementById("identifier-empty");
const result = document.getElementById("identifier-result");
let ctx = null;

if (upload && canvas) {
  upload.addEventListener("change", () => {
    const file = upload.files[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => {
      const maxWidth = 760, maxHeight = 420;
      const scale = Math.min(maxWidth / img.width, maxHeight / img.height, 1);
      canvas.width = Math.round(img.width * scale);
      canvas.height = Math.round(img.height * scale);
      ctx = canvas.getContext("2d", { willReadFrequently: true });
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      canvas.hidden = false;
      stage.querySelector(".empty-preview")?.remove();
      stage.classList.add("has-image");
      URL.revokeObjectURL(url);
    };
    img.src = url;
  });

  canvas.addEventListener("click", (event) => {
    if (!ctx) return;
    const rect = canvas.getBoundingClientRect();
    const x = Math.max(0, Math.min(canvas.width - 1, Math.floor((event.clientX - rect.left) * canvas.width / rect.width)));
    const y = Math.max(0, Math.min(canvas.height - 1, Math.floor((event.clientY - rect.top) * canvas.height / rect.height)));
    const [r, g, b] = ctx.getImageData(x, y, 1, 1).data;
    const hex = "#" + [r, g, b].map(v => v.toString(16).padStart(2, "0")).join("").toUpperCase();
    document.getElementById("pixel-x").value = x;
    document.getElementById("pixel-y").value = y;
    document.getElementById("selected-swatch").style.background = hex;
    document.getElementById("color-name").textContent = "Warna terpilih";
    document.getElementById("color-rgb").textContent = `(${r}, ${g}, ${b})`;
    document.getElementById("color-hex").textContent = hex;
    empty.hidden = true;
    result.hidden = false;
  });
}
