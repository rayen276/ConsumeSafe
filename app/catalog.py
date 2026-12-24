import json
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "products.json"
THRESHOLD = 0.8  # similarité minimale pour accepter une faute de frappe


def normalize(text):
    """Minuscules, sans accents, voyelles arabes ni ponctuation."""
    text = unicodedata.normalize("NFKD", text).casefold().replace("ـ", "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join("".join(c if c.isalnum() else " " for c in text).split())


def load_catalog(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def score(query_words, name):
    """Meilleure ressemblance entre un nom et un groupe de mots de la recherche."""
    target = normalize(name).replace(" ", "")
    best = 0.0
    for size in range(1, len(normalize(name).split()) + 2):
        for start in range(len(query_words) - size + 1):
            part = "".join(query_words[start:start + size])
            if part == target:
                return 1.0
            if len(target) >= 4:
                ratio = SequenceMatcher(None, part, target).ratio()
                best = max(best, ratio)
    return best


def search(catalog, query):
    """Retourne le produit le plus proche de la recherche, ou None."""
    words = normalize(query).split()
    best, best_score = None, 0.0
    for product in catalog["products"]:
        names = [product["name"], product["brand"], *product["aliases"]]
        value = max(score(words, name) for name in names)
        if value > best_score:
            best, best_score = product, value
    return best if best_score >= THRESHOLD else None
