from flask import Flask, render_template, request
import os

from utils import load_data, basic_info, save_histograms

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    try:

        if "file" not in request.files:
            return "No file uploaded"

        file = request.files["file"]

        if file.filename == "":
            return "No file selected"

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        print("Saved File:", filepath)

        df = load_data(filepath)

        info = basic_info(df)

        images = save_histograms(df)

        print("Images:", images)

        return render_template(
            "dashboard.html",
            info=info,
            images=images
        )

    except Exception as e:

        print("ERROR:", e)

        return f"""
        <h2>Error Occurred</h2>
        <p>{e}</p>
        """


if __name__ == "__main__":
    app.run(
        debug=False,
        use_reloader=False
    )