from transformers import pipeline

# Load models once
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
sentiment_model = pipeline("sentiment-analysis")

def summarize_text(text):
    result = summarizer(text, max_length=50, min_length=20, do_sample=False)
    return result[0]['summary_text']

def analyze_sentiment(text):
    result = sentiment_model(text)
    return result[0]['label']

def classify_category(text):
    text = text.lower()

    if "coach" in text:
        return "Coaching"
    elif "ground" in text or "field" in text:
        return "Facility"
    elif "fee" in text:
        return "Fees"
    elif "time" in text:
        return "Timing"
    else:
        return "General"