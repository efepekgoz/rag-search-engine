import json
import os

DEFAULT_SEARCH_LIMIT = 5

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "movies.json")
STOPWORDS_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "stopwords.txt")

def load_movies() -> list[dict]:
    with open(DATA_PATH, "r") as f:
        data = json.load(f)
    return data["movies"]

def load_stopwords() -> list[dict]:
    with open(STOPWORDS_PATH,"r") as f:
        data = f.read()
        return data.splitlines()