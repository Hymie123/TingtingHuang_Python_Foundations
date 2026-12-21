from json import load
from pathlib import Path

from flask import Flask, jsonify, render_template


app = Flask(__name__)
PROJECT_ROOT = Path(__file__).parent
SUMMARY_PATH = PROJECT_ROOT / "data" / "summary.json"


def load_summary():
    "Load the completed analysis exported by the notebook."
    with SUMMARY_PATH.open("r", encoding="utf-8") as file:
        return load(file)


@app.route("/")
def home():
    summary = load_summary()
    return render_template(
        "index.html",
        summary=summary,
        page_title=summary["project_title"],
    )


@app.route("/findings")
def findings():
    summary = load_summary()
    return render_template(
        "findings.html",
        findings=summary["findings"],
        page_title="Key Findings",
    )


@app.route("/api/summary")
def api_summary():
    return jsonify(load_summary())


if __name__ == "__main__":
    app.run(debug=True)