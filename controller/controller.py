from flask import Blueprint, request, jsonify
from services.complaint_service import process_complaint, fetch_complaints
from services.ai_models import summarize_text, analyze_sentiment

complaint_bp = Blueprint("complaint", __name__)

# 1️⃣ Summarization
@complaint_bp.route("/summarize", methods=["POST"])
def summarize():
    data = request.json
    text = data.get("text")

    summary = summarize_text(text)
    return jsonify({"summary": summary})


# 2️⃣ Sentiment
@complaint_bp.route("/sentiment", methods=["POST"])
def sentiment():
    data = request.json
    text = data.get("text")

    sentiment = analyze_sentiment(text)
    return jsonify({"sentiment": sentiment})


# 3️⃣ Full Analysis + Save
@complaint_bp.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    text = data.get("text")

    result = process_complaint(text)
    return jsonify(result)


# 4️⃣ Get all complaints (for dashboard)
@complaint_bp.route("/complaints", methods=["GET"])
def get_complaints():
    complaints = fetch_complaints()
    return jsonify(complaints)