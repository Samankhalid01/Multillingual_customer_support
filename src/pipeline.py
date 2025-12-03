from src.language_detector import detect_language
from src.translator import Translator
from src.sentiment_analyzer import SentimentAnalyzer
from src.category_classifier import CategoryClassifier
from src.responder import Responder
from src.utils import save_results, log_error, logger
from datetime import datetime

class SupportPipeline:
    def __init__(self):
        logger.info("Initializing Support Pipeline...")
        self.translator = Translator()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.classifier = CategoryClassifier()
        self.responder = Responder()
        logger.info("Pipeline initialized.")

    def process_message(self, customer_name, message, timestamp=None):
        try:
            logger.info(f"Processing message from {customer_name}...")
            
            # 1. Detect Language
            lang = detect_language(message)
            
            # 2. Translate to English
            translated_message = self.translator.translate(message, src_lang_code=lang)
            
            # 3. Analyze Sentiment (on translated text)
            sentiment = self.sentiment_analyzer.analyze(translated_message)
            
            # 4. Classify Category (on translated text)
            category = self.classifier.classify(translated_message)
            
            # 5. Generate Response
            response = self.responder.generate_response(translated_message, category, sentiment, lang)
            
            # 6. Construct Result
            result = {
                "customer_name": customer_name,
                "original_message": message,
                "detected_language": lang,
                "translated_message": translated_message,
                "sentiment": sentiment,
                "issue_category": category,
                "ai_response": response,
                "timestamp": timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # 7. Save Results
            save_results(result, output_format="json")
            save_results(result, output_format="csv")
            
            return result

        except Exception as e:
            log_error("Pipeline processing failed", e)
            return None
