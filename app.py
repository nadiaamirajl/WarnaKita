from flask import Flask, render_template
from routes.identifier import identifier_bp
from routes.simulator import simulator_bp
from routes.palette_checker import palette_bp
from routes.replacer import replacer_bp

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-this-before-deployment"
    app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

    app.register_blueprint(identifier_bp)
    app.register_blueprint(simulator_bp)
    app.register_blueprint(palette_bp)
    app.register_blueprint(replacer_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.errorhandler(413)
    def too_large(_error):
        return render_template(
            "error.html",
            title="File terlalu besar",
            message="Ukuran gambar maksimal 5 MB."
        ), 413

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
