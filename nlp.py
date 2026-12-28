# nlp.py - word analysis, sentiment and sentence similarity
import re
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

GOOD_WORDS = ["good", "great", "excellent", "love", "helpful",
              "amazing", "happy", "clear", "useful", "success"]
BAD_WORDS = ["bad", "poor", "hate", "awful", "slow",
             "broken", "confusing", "sad", "failure", "worst"]


def analyze(text):
    # split the text into small-letter words
    words = re.findall(r"[a-z0-9']+", text.lower())

    # count the important words (skip "the", "is", "and"...)
    counts = {}
    for word in words:
        if word not in ENGLISH_STOP_WORDS:
            counts[word] = counts.get(word, 0) + 1

    # top 10 most used words
    keywords = sorted(counts, key=counts.get, reverse=True)[:10]

    # set() removes repeated words
    return {"characters": len(text), "words": len(words),
            "unique_words": len(set(words)), "keywords": keywords, "tokens": words}


def sentiment(text):
    words = set(re.findall(r"[a-z]+", text.lower()))

    # +1 for each good word, -1 for each bad word
    score = 0
    for word in words:
        if word in GOOD_WORDS:
            score = score + 1
        if word in BAD_WORDS:
            score = score - 1

    label = "neutral"
    if score > 0:
        label = "positive"
    if score < 0:
        label = "negative"

    return {"label": label, "score": score,
            "note": "A small rule-based teaching demo, not a production sentiment model."}


def compare(text_a, text_b):
    # TF-IDF turns each sentence into a list of numbers
    vectorizer = TfidfVectorizer()
    numbers = vectorizer.fit_transform([text_a, text_b])

    # cosine similarity: 1 = same words, 0 = no common words
    score = cosine_similarity(numbers[0], numbers[1])[0][0]

    return {"similarity": round(float(score), 4), "method": "TF-IDF cosine similarity",
            "note": "Lexical baseline; install sentence-transformers for dense semantic embeddings."}
