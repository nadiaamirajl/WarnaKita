const upload = document.getElementById("image-upload");
const form = upload?.closest("form");

if (form) {
  const original = document.getElementById("original-preview");
  const simulated = document.getElementById("simulated-preview");
  const cvd = document.getElementById("cvd-type");
  const submit = form.querySelector('button[type="submit"]');
  const download = document.getElementById("simulator-download");
  const feedback = document.getElementById("simulator-feedback");
  let originalUrl = null;
  let resultUrl = null;
  let revision = 0;
  const initialPreview = original.innerHTML;

  function showImage(panel, url, alt) {
    const image = document.createElement("img");
    image.src = url;
    image.alt = alt;
    image.style.objectFit = "contain";
    panel.replaceChildren(image);
  }

  function clearResult() {
    if (resultUrl) URL.revokeObjectURL(resultUrl);
    resultUrl = null;
    download.style.display = "none";
    download.removeAttribute("href");
    simulated.innerHTML = '<div class="empty-preview"><small>Hasil simulasi akan muncul di sini.</small></div>';
    feedback.textContent = "";
  }

  upload.addEventListener("change", () => {
    revision++;
    clearResult();
    if (originalUrl) URL.revokeObjectURL(originalUrl);
    originalUrl = null;
    const file = upload.files[0];
    if (!file) {
      original.innerHTML = initialPreview;
      return;
    }
    if (!/\.(png|jpe?g)$/i.test(file.name) || file.size > 4 * 1024 * 1024) {
      upload.value = "";
      original.innerHTML = initialPreview;
      feedback.textContent = "Gunakan gambar PNG, JPG, atau JPEG dengan ukuran maksimal 4 MB.";
      return;
    }
    originalUrl = URL.createObjectURL(file);
    showImage(original, originalUrl, "Gambar asli");
  });

  cvd.addEventListener("change", () => {
    revision++;
    clearResult();
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearResult();
    if (!upload.files[0]) {
      feedback.textContent = "Pilih gambar terlebih dahulu.";
      return;
    }
    const currentRevision = ++revision;
    const kind = cvd.value;
    const data = new FormData(form);
    submit.disabled = true;
    const oldText = submit.textContent;
    submit.textContent = "Memproses...";

    try {
      const response = await fetch(form.action, { method: "POST", body: data });
      if (currentRevision !== revision) return;
      if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(error.error || (response.status === 413 ? "Ukuran gambar terlalu besar." : "Simulasi gagal. Coba lagi."));
      }
      const blob = await response.blob();
      if (currentRevision !== revision) return;
      if (!blob.type.startsWith("image/")) throw new Error("Respons server bukan gambar.");
      resultUrl = URL.createObjectURL(blob);
      showImage(simulated, resultUrl, "Hasil simulasi " + kind);
      download.href = resultUrl;
      download.download = `warnakita-${kind}.png`;
      download.style.display = "inline-flex";
      feedback.textContent = "Simulasi berhasil.";
    } catch (error) {
      if (currentRevision === revision) feedback.textContent = error.message;
    } finally {
      submit.disabled = false;
      submit.textContent = oldText;
    }
  });
}