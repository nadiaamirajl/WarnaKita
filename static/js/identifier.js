const upload = document.getElementById("image-upload");
const canvas = document.getElementById("identifier-canvas");
const stage = document.getElementById("identifier-stage");
const form = document.getElementById("identifier-form");

const empty = document.getElementById("identifier-empty");
const result = document.getElementById("identifier-result");
const message = document.getElementById("identifier-message");

if (upload && canvas && form) {
    // Membuat gambar contoh otomatis saat halaman dibuka
    function drawSampleImage() {
        canvas.width = 760;
        canvas.height = 420;

        const ctx = canvas.getContext("2d", {
            willReadFrequently: true
        });

        // Background langit
        const sky = ctx.createLinearGradient(0, 0, 0, 420);
        sky.addColorStop(0, "#D9EAF5");
        sky.addColorStop(1, "#F8E6D8");

        ctx.fillStyle = sky;
        ctx.fillRect(0, 0, 760, 420);

        // Matahari
        ctx.beginPath();
        ctx.arc(590, 105, 55, 0, Math.PI * 2);
        ctx.fillStyle = "#F5BE69";
        ctx.fill();

        // Awan
        ctx.fillStyle = "#FFFFFF";

        ctx.beginPath();
        ctx.arc(155, 105, 30, 0, Math.PI * 2);
        ctx.arc(190, 90, 38, 0, Math.PI * 2);
        ctx.arc(225, 108, 28, 0, Math.PI * 2);
        ctx.fill();

        // Gunung pertama
        ctx.beginPath();
        ctx.moveTo(0, 310);
        ctx.lineTo(230, 110);
        ctx.lineTo(440, 310);
        ctx.closePath();
        ctx.fillStyle = "#8299B8";
        ctx.fill();

        // Gunung kedua
        ctx.beginPath();
        ctx.moveTo(290, 310);
        ctx.lineTo(520, 145);
        ctx.lineTo(760, 310);
        ctx.closePath();
        ctx.fillStyle = "#A8B9C9";
        ctx.fill();

        // Bukit depan
        ctx.beginPath();
        ctx.moveTo(0, 300);
        ctx.quadraticCurveTo(180, 230, 360, 315);
        ctx.quadraticCurveTo(570, 390, 760, 270);
        ctx.lineTo(760, 420);
        ctx.lineTo(0, 420);
        ctx.closePath();
        ctx.fillStyle = "#91A88A";
        ctx.fill();

        // Bukit bagian bawah
        ctx.beginPath();
        ctx.moveTo(0, 365);
        ctx.quadraticCurveTo(250, 300, 480, 375);
        ctx.quadraticCurveTo(650, 420, 760, 340);
        ctx.lineTo(760, 420);
        ctx.lineTo(0, 420);
        ctx.closePath();
        ctx.fillStyle = "#6F927B";
        ctx.fill();

        // Menampilkan gambar contoh
        canvas.hidden = false;

        stage.querySelector(".sample-loading")?.remove();
        stage.classList.add("has-image");

        message.textContent =
            "Klik gambar contoh untuk memilih warna";
    }

    // Jalankan gambar contoh saat halaman dibuka
    
// Memuat gambar contoh dari folder static/images
function loadSampleImage() {
    const img = new Image();

    img.onload = () => {
        const maxWidth = 760;
        const maxHeight = 420;

        const scale = Math.min(
            maxWidth / img.width,
            maxHeight / img.height,
            1
        );

        canvas.width = Math.round(img.width * scale);
        canvas.height = Math.round(img.height * scale);

        const ctx = canvas.getContext("2d", {
            willReadFrequently: true
        });

        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);

        canvas.hidden = false;

        stage.querySelector(".sample-loading")?.remove();
        stage.classList.add("has-image");

        message.textContent =
            "Klik gambar contoh untuk memilih warna.";
    };

    img.onerror = () => {
        message.textContent =
            "Gambar contoh gagal dimuat. Silakan unggah gambar sendiri.";
    };

    img.src = canvas.dataset.sampleSrc;
}

// Menampilkan gambar contoh saat halaman dibuka
loadSampleImage();


    // Menampilkan gambar yang diunggah
    upload.addEventListener("change", () => {
        const file = upload.files[0];
        if (!file) return;

        if (file.size > 5 * 1024 * 1024) {
            message.textContent = "Ukuran gambar maksimal 5 MB.";
            upload.value = "";
            return;
        }

        const url = URL.createObjectURL(file);
        const img = new Image();

        img.onload = () => {
            const maxWidth = 760;
            const maxHeight = 420;

            const scale = Math.min(
                maxWidth / img.width,
                maxHeight / img.height,
                1
            );

            canvas.width = Math.round(img.width * scale);
            canvas.height = Math.round(img.height * scale);

            canvas.dataset.originalWidth = img.naturalWidth;
            canvas.dataset.originalHeight = img.naturalHeight;

            const ctx = canvas.getContext("2d", {
                willReadFrequently: true
            });

            ctx.drawImage(img, 0, 0, canvas.width, canvas.height);

            canvas.hidden = false;

            stage.querySelector(".sample-loading")?.remove();
            stage.querySelector(".empty-preview")?.remove();
            stage.classList.add("has-image");

            empty.hidden = false;
            result.hidden = true;

            message.textContent =
                "Klik bagian gambar untuk memilih warna.";

            URL.revokeObjectURL(url);
        };

        img.onerror = () => {
            URL.revokeObjectURL(url);
            message.textContent = "Gambar gagal dimuat.";
        };

        img.src = url;
    });


    // Memilih piksel pada gambar
    canvas.addEventListener("click", async (event) => {

        if (canvas.hidden || !canvas.width || !canvas.height) {
            return;
        }

        const ctx = canvas.getContext("2d");

        const rect = canvas.getBoundingClientRect();

        const canvasX = Math.max(
            0,
            Math.min(
                canvas.width - 1,
                Math.floor(
                    (event.clientX - rect.left) *
                    canvas.width / rect.width
                )
            )
        );

        const canvasY = Math.max(
            0,
            Math.min(
                canvas.height - 1,
                Math.floor(
                    (event.clientY - rect.top) *
                    canvas.height / rect.height
                )
            )
        );

        const hasUpload = upload.files.length > 0;

        // Menyesuaikan koordinat jika gambar diperkecil di canvas
        const originalWidth =
            Number(canvas.dataset.originalWidth) || canvas.width;

        const originalHeight =
            Number(canvas.dataset.originalHeight) || canvas.height;

        const x = hasUpload
            ? Math.floor(canvasX * originalWidth / canvas.width)
            : canvasX;

        const y = hasUpload
            ? Math.floor(canvasY * originalHeight / canvas.height)
            : canvasY;

        document.getElementById("pixel-x").value = x;
        document.getElementById("pixel-y").value = y;

        message.textContent = "Sedang membaca warna...";

        try {
            const formData = new FormData(form);

            formData.set("x", x);
            formData.set("y", y);

            // Jika menggunakan gambar contoh dari canvas
            if (!hasUpload) {
                formData.set(
                    "image_data",
                    canvas.toDataURL("image/png")
                );
            }

            const response = await fetch(form.action, {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Gagal membaca warna.");
            }

            // Menampilkan hasil dari Flask
            document.getElementById("selected-swatch")
                .style.background = data.hex;

            document.getElementById("color-name")
                .textContent = data.name;

            document.getElementById("color-rgb")
                .textContent = data.rgb;

            document.getElementById("color-hex")
                .textContent = data.hex;

            empty.hidden = true;
            result.hidden = false;

            message.textContent = "Warna berhasil diidentifikasi";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}