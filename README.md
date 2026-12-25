# Giovanni Vera portfolio

A Flask site that is saved as plain files for GitHub Pages.

## Run it on your Mac

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    flask --app app run --debug --port 8000

Open http://localhost:8000

## Change it

- `data.py`: the text on the main page
- `details.py`: the extra text, pictures and links on each project page
- `static/style.css`: colors are at the top
- `static/resume.pdf`: add this file and a View resume button appears

## Update the live files

    python3 build.py

This saves the finished site in `docs/`. Commit and push it to update the live site.
