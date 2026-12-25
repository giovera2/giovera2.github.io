"""Turns the Flask site into plain files inside docs/ for GitHub Pages."""
from pathlib import Path

from flask_frozen import Freezer

from app import app

app.config["FREEZER_DESTINATION"] = "docs"
app.config["FREEZER_RELATIVE_URLS"] = True

if __name__ == "__main__":
    Freezer(app).freeze()
    Path("docs/.nojekyll").touch()
    print("Done. Your finished site is in the docs folder.")
