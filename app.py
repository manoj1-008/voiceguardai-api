from flask import Flask, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.utils import secure_filename
import os

from config import API_KEY, MAX_CONTENT_LENGTH
from utils.validator import allowed_file
from utils.detector import mock_detect

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
app.config["UPLOAD_FOLDER"] = "uploads"

os.makedirs("uploads", exist_ok=True)

limiter = Limiter(
    key_func=get_remote_address,
    app=app,
    default_limits=["20 per minute"]
)

def authenticate(req):
    return req.headers.get("X-API-KEY") == API_KEY

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "VoiceGuardAI API"})

@app.route("/analyze", methods=["POST"])
@limiter.limit("5 per minute")
def analyze():
    if not authenticate(request):
        return jsonify({"error": "Unauthorized"}), 401

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    allowed, media_type = allowed_file(file.filename)
    if not allowed:
        return jsonify({"error": "Unsupported file type"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    result = mock_detect(media_type)

    return jsonify({
        "status": "success",
        "filename": filename,
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True)
