from flask import Flask, abort, send_from_directory
from pathlib import Path

BASE = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=None)


@app.route("/")
def home():
    return send_from_directory(BASE, "index.html")


@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(BASE / "assets", filename)


if __name__ == "__main__":
    app.run(debug=False)
