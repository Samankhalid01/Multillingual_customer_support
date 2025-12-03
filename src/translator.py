from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from src.utils import logger, log_error
import torch
import os

class Translator:
    def __init__(self, model_name="facebook/nllb-200-distilled-600M"):
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self._load_model()

    def _load_model(self):
        try:
            logger.info(f"Loading translation model: {self.model_name}...")
            
            # Save models locally in the project folder
            local_model_dir = os.path.join(os.getcwd(), "models")
            
            # Load tokenizer and model directly
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                cache_dir=local_model_dir
            )
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                cache_dir=local_model_dir
            )
            
            # Move to GPU if available
            if torch.cuda.is_available():
                self.model = self.model.cuda()
            
            logger.info("Translation model loaded successfully.")
        except Exception as e:
            log_error("Failed to load translation model", e)

    def translate(self, text, src_lang_code, target_lang="eng_Latn"):
        """
        Translates text from source language to target language (default English).
        NLLB uses specific language codes (e.g., 'spa_Latn' for Spanish).
        """
        if not text or not isinstance(text, str):
            return ""
        
        if not self.tokenizer or not self.model:
            logger.warning("Translation model not loaded, returning original text")
            return text

        # Simple mapping for common languages to NLLB codes
        lang_map = {
            "en": "eng_Latn",
            "es": "spa_Latn",
            "fr": "fra_Latn",
            "de": "deu_Latn",
            "ur": "urd_Arab",
            "hi": "hin_Deva",
            "zh-cn": "zho_Hans",
            "ar": "arb_Arab",
            "unknown": "eng_Latn"
        }

        nllb_src = lang_map.get(src_lang_code, "eng_Latn")
        
        # If source is already English, return as is
        if nllb_src == "eng_Latn" and target_lang == "eng_Latn":
            return text

        try:
            # Set source language for tokenizer
            self.tokenizer.src_lang = nllb_src
            
            # Tokenize
            inputs = self.tokenizer(text, return_tensors="pt", padding=True)
            
            # Move to GPU if model is on GPU
            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}
            
            # Get target language token ID
            target_lang_token = self.tokenizer.lang_code_to_id.get(target_lang)
            if target_lang_token is None:
                logger.warning(f"Target language {target_lang} not found, using default")
                target_lang_token = self.tokenizer.lang_code_to_id["eng_Latn"]
            
            # Generate translation
            translated_tokens = self.model.generate(
                **inputs,
                forced_bos_token_id=target_lang_token,
                max_length=512
            )
            
            # Decode
            translated_text = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)[0]
            logger.info(f"Translated '{text}' ({src_lang_code}) -> '{translated_text}'")
            return translated_text
            
        except Exception as e:
            log_error(f"Translation failed for text: {text}", e)
            return text # Return original text on failure
