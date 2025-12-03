from transformers import pipeline
from src.utils import logger, log_error
import torch
import os

class SentimentAnalyzer:
    def __init__(self, model_name="distilbert-base-uncased-finetuned-sst-2-english"):
        self.model_name = model_name
        self.pipeline = None
        self._load_model()

    def _load_model(self):
        try:
            logger.info(f"Loading sentiment model: {self.model_name}...")
            device = 0 if torch.cuda.is_available() else -1
            
            # Save models locally in the project folder
            local_model_dir = os.path.join(os.getcwd(), "models")
            
            self.pipeline = pipeline(
                "sentiment-analysis", 
                model=self.model_name, 
                device=device,
                model_kwargs={"cache_dir": local_model_dir}
            )
            logger.info("Sentiment model loaded successfully.")
        except Exception as e:
            log_error("Failed to load sentiment model", e)

    def analyze(self, text):
        """
        Analyzes sentiment of the English text.
        Returns: 'positive', 'neutral', or 'negative'
        """
        if not text:
            return "neutral"
        
        if not self.pipeline:
            logger.warning("Sentiment model not loaded")
            return "neutral"

        try:
            # The model returns labels like 'POSITIVE' or 'NEGATIVE'
            result = self.pipeline(text)[0]
            label = result['label'].lower()
            
            # DistilBERT SST-2 only has positive/negative, no neutral
            # We can consider low confidence as neutral
            score = result['score']
            if score < 0.6:
                label = "neutral"
            
            logger.info(f"Sentiment for '{text}': {label} (confidence: {score:.2f})")
            return label
        except Exception as e:
            log_error(f"Sentiment analysis failed for: {text}", e)
            return "unknown"
