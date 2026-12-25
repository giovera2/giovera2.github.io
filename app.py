import re
from pathlib import Path

from flask import Flask, abort, render_template

import data
from details import DETAILS

app = Flask(__name__)


@app.template_filter("slug")
def slug(name):
    """Turn 'Network File System' into 'network-file-system' for the address."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


@app.route("/")
def home():
    # The resume button only appears if static/resume.pdf exists.
    has_resume = (Path(app.static_folder) / "resume.pdf").exists()
    return render_template("index.html", site=data, has_resume=has_resume)


@app.route("/projects/<name>/")
def project_page(name):
    for i, project in enumerate(data.PROJECTS):
        if slug(project["name"]) == name:
            next_project = data.PROJECTS[(i + 1) % len(data.PROJECTS)]
            return render_template(
                "project.html",
                site=data,
                project=project,
                details=DETAILS.get(project["name"], {}),
                next_project=next_project,
            )
    abort(404)
