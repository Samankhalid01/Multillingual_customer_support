# Multilingual Customer Support AI

An AI-powered customer support system that understands, translates, analyzes, and responds to customer messages in multiple languages.

## Features
- **Language Detection**: Automatically detects the language of the input message.
- **Translation**: Translates messages to English using HuggingFace NLLB.
- **Sentiment Analysis**: Determines if the message is positive, neutral, or negative.
- **Categorization**: Classifies issues into Billing, Technical, Onboarding, Bug, or General.
- **AI Response**: Generates context-aware responses (uses OpenAI if API key provided, otherwise templates).
- **Logging**: Saves results to JSON and CSV.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables**:
   Create a `.env` file in the root directory if you want to use OpenAI:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

### CLI Commands

**Process a Single Message**:
```bash
python support_ai.py --input "Necesito ayuda con mi factura."
```

**Process a CSV File**:
```bash
python support_ai.py --file data/input.csv
```

## Output
Results are saved in:
- `data/results.json`
- `data/results.csv`
- `process_log.txt` (Logs)
- `errors.log` (Errors)
