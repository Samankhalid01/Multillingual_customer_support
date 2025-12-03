import os
from openai import OpenAI
from src.utils import logger, log_error
from dotenv import load_dotenv

load_dotenv()

class Responder:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = None
        if self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
            except Exception as e:
                log_error("Failed to initialize OpenAI client", e)
        else:
            logger.warning("OPENAI_API_KEY not found. Using fallback templates.")

    def generate_response(self, message, category, sentiment, language):
        """
        Generates a response using OpenAI or templates.
        """
        if self.client:
            return self._generate_ai_response(message, category, sentiment, language)
        else:
            return self._generate_template_response(category, sentiment, language)

    def _generate_ai_response(self, message, category, sentiment, language):
        try:
            prompt = f"""
            You are a helpful customer support agent.
            Customer Message: "{message}"
            Detected Language: {language}
            Issue Category: {category}
            Sentiment: {sentiment}

            Draft a polite, professional, and helpful response in English. 
            If the sentiment is negative, be empathetic.
            If the category is billing, ask for invoice details.
            If technical, ask for screenshots or logs.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful customer support assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            log_error("OpenAI response generation failed", e)
            return self._generate_template_response(category, sentiment, language)

    def _generate_template_response(self, category, sentiment, language):
        """
        Fallback templates if AI is unavailable.
        """
        templates = {
            "billing": "I understand you have a billing question. Could you please provide your invoice number so I can check?",
            "technical": "I'm sorry you're facing technical issues. Could you please describe what happened right before the error?",
            "onboarding": "Welcome! I'd be happy to help you get started. Have you checked our getting started guide?",
            "bug": "Thanks for reporting this bug. Could you share the steps to reproduce it?",
            "general": "How can I help you today?"
        }
        
        base_response = templates.get(category, templates["general"])
        
        if sentiment == "negative":
            base_response = "I apologize for the inconvenience. " + base_response
            
        return f"[Auto-Reply] {base_response}"
