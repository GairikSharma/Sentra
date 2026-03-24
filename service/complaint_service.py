from services.ai_models import summarize_text, analyze_sentiment, classify_category
from repositories.complaint_repository import save_complaint, get_all_complaints
from utils.helpers import get_priority
from datetime import datetime

def process_complaint(text):
    summary = summarize_text(text)
    sentiment = analyze_sentiment(text)
    category = classify_category(text)
    priority = get_priority(sentiment)

    data = {
        "text": text,
        "summary": summary,
        "sentiment": sentiment,
        "category": category,
        "priority": priority,
        "createdAt": datetime.utcnow()
    }

    save_complaint(data)

    return data

def fetch_complaints():
    return get_all_complaints()