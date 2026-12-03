from flask import Blueprint, render_template, request, flash
simulator_bp = Blueprint("simulator", __name__)

@simulator_bp.route("/simulator", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 2:
        # Baca upload, panggil simulate_image(image, cvd_type),
        # lalu tampilkan hasil simulasi dan sediakan download.
        flash("Preview dan pilihan CVD sudah tersedia. Hubungkan proses simulasi di routes/simulator.py.")
    return render_template("simulator.html")
