from pathlib import Path
from flask import Flask, render_template, request

# Resolve templates directory relative to this file (works on Windows & test loaders)
_TEMPLATES = Path(__file__).resolve().parent / "templates"
_TEMPLATES.mkdir(parents=True, exist_ok=True)

# Ensure the HTML template exists with Jinja auto-escaped {{ q }}
_TPL = _TEMPLATES / "search.html"
if not _TPL.exists():
    _TPL.write_text("<html><body>Results for: {{ q }}</body></html>", encoding="utf-8")

# Point Flask explicitly to the resolved templates folder
app = Flask(__name__, template_folder=str(_TEMPLATES))


@app.route("/search")
def search():
    # Read the search query parameter, defaulting to an empty string
    q = request.args.get("q", "")

    # Render search.html so Jinja escapes special HTML characters in q
    resp = app.make_response(render_template("search.html", q=q))

    # Add security headers to reduce MIME-sniffing and restrict script sources
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'"
    return resp