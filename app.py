from flask import Flask, render_template, send_from_directory, abort
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
PAPERS_DIR = "/data/papers"

app = Flask(__name__)


def humanize_filename(filename: str) -> str:
    name = os.path.splitext(filename)[0]
    name = name.replace("_", " ").replace("-", " ")
    return name


def load_papers():
    papers = []

    for fname in sorted(os.listdir(PAPERS_DIR)):
        if not fname.lower().endswith(".pdf"):
            continue

        papers.append({
            "filename": fname,
            "title": humanize_filename(fname)
        })

    return papers


@app.route("/")
def index():
    papers = load_papers()
    return render_template("index.html", papers=papers)


@app.route("/paper/<path:filename>")
def serve_pdf(filename):
    pdf_path = os.path.join(PAPERS_DIR, filename)

    if not os.path.exists(pdf_path):
        abort(404)

    return send_from_directory(PAPERS_DIR, filename)


if __name__ == "__main__":
    app.run(debug=True)
