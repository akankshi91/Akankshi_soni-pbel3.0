import re
import nltk
from nltk.corpus import stopwords

# Download stopwords (only runs the first time)
nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))


def preprocess_text(text):
    """
    Clean the extracted resume text.
    """

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    # Split into words
    words = text.split()

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    # Join words back into a string
    cleaned_text = " ".join(words)

    return cleaned_text