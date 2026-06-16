import re
import nltk

nltk.download('stopwords', quiet=True)
nltk.download('punkt',     quiet=True)

from nltk.corpus import stopwords

STOP_WORDS = set(stopwords.words('english'))


def clean_text(text: str) -> str:
    """
    Lowercase → remove special chars → remove stopwords → return clean string.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    tokens = [
        word for word in text.split()
        if word not in STOP_WORDS and len(word) > 1
    ]
    return ' '.join(tokens)