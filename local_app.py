from pathlib import Path

from flask import send_from_directory

from api.index import app


BASE_DIR = Path(__file__).resolve().parent


@app.get("/")
def serve_index():
    return send_from_directory(BASE_DIR, "index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, debug=True)
