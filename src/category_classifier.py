import re
from src.utils import logger

try:
    # Optional packages for embedding-based classifier
    from sentence_transformers import SentenceTransformer
    from sklearn.linear_model import LogisticRegression
    import joblib
    _HAS_EMBEDDING_LIBS = True
except Exception:
    _HAS_EMBEDDING_LIBS = False


class CategoryClassifier:
    def __init__(self):
        # Rule-based keywords for classification (expanded)
        self.categories = {
            "billing": [
                "invoice", "bill", "payment", "charge", "refund", "cost", "price",
                "subscription", "credit card", "card", "billing", "receipt", "invoice"
            ],
            "technical": [
                "error", "crash", "bug", "fail", "not working", "glitch", "screen",
                "login", "password", "access", "latency", "timeout", "slow", "install"
            ],
            "onboarding": [
                "start", "how to", "guide", "tutorial", "account", "register", "signup",
                "create", "new", "setup", "getting started", "onboard"
            ],
            "bug": [
                "broken", "exception", "traceback", "404", "500", "freeze", "loop",
                "reproduce", "regression", "bug"
            ],
            "general": []  # Default
        }

        # Embedding-based classifier attributes (optional)
        self.embedding_model = None
        self._clf = None

    def _tokenize(self, text):
        return re.findall(r"\w+", text.lower())

    def classify(self, text):
        """Classify text using embedding model (if trained) otherwise rule-based matching.

        Returns one of: billing, technical, onboarding, bug, general
        """
        if not text:
            return "general"

        text_lower = text.lower()

        # If an embedding classifier is trained, prefer it (more robust)
        if self._clf is not None and _HAS_EMBEDDING_LIBS:
            try:
                emb = self.embedding_model.encode([text_lower])
                pred = self._clf.predict(emb)
                category = pred[0]
                logger.info(f"(Embedding) Classified '{text}' as {category}")
                return category
            except Exception as e:
                logger.error(f"Embedding classification failed: {e}")

        # Rule-based (fallback)
        tokens = set(self._tokenize(text))

        # First check for multi-word keywords or substrings
        for category, keywords in self.categories.items():
            for keyword in keywords:
                if " " in keyword:
                    if keyword in text_lower:
                        logger.info(f"Classified '{text}' as {category}")
                        return category

        # Then check for single-word matches
        for category, keywords in self.categories.items():
            for keyword in keywords:
                if " " not in keyword and keyword in tokens:
                    logger.info(f"Classified '{text}' as {category}")
                    return category

        logger.info(f"Classified '{text}' as general")
        return "general"

    # ---- Optional embedding-based utilities ----
    def load_embedding_model(self, model_name="all-MiniLM-L6-v2"):
        if not _HAS_EMBEDDING_LIBS:
            raise RuntimeError("sentence-transformers and sklearn are required for embedding-based classifier")
        self.embedding_model = SentenceTransformer(model_name)
        logger.info(f"Loaded embedding model: {model_name}")

    def train_embedding_classifier(self, texts, labels):
        """Train a small classifier on top of sentence embeddings.

        texts: list of str
        labels: list of category strings (must match keys in self.categories)
        """
        if not _HAS_EMBEDDING_LIBS:
            raise RuntimeError("sentence-transformers and sklearn are required for embedding-based classifier")

        if self.embedding_model is None:
            self.load_embedding_model()

        X = self.embedding_model.encode(texts)
        clf = LogisticRegression(max_iter=1000)
        clf.fit(X, labels)
        self._clf = clf
        logger.info("Trained embedding-based classifier")

    def save_embedding_classifier(self, path):
        if self._clf is None:
            raise RuntimeError("No trained classifier to save")
        joblib.dump({"clf": self._clf}, path)
        logger.info(f"Saved embedding classifier to {path}")

    def load_embedding_classifier(self, path, model_name="all-MiniLM-L6-v2"):
        if not _HAS_EMBEDDING_LIBS:
            raise RuntimeError("sentence-transformers and sklearn are required for embedding-based classifier")
        self.load_embedding_model(model_name)
        data = joblib.load(path)
        self._clf = data.get("clf")
        logger.info(f"Loaded embedding classifier from {path}")
