from pathlib import Path

from flask import Flask, render_template

import data

app = Flask(__name__)


@app.route("/")
def home():
    # The resume button only appears if static/resume.pdf exists.
    has_resume = (Path(app.static_folder) / "resume.pdf").exists()
    return render_template("index.html", site=data, has_resume=has_resume)
