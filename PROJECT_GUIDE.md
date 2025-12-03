# 🚀 Multilingual Customer Support AI - Complete Guide

## ✅ What Has Been Built

A fully functional AI-powered customer support system that:
- ✅ Detects language automatically (supports 200+ languages)
- ✅ Translates messages to English using Meta's NLLB model
- ✅ Analyzes sentiment (positive/negative/neutral)
- ✅ Categorizes issues (billing, technical, onboarding, bug, general)
- ✅ Generates AI responses (with OpenAI or template fallback)
- ✅ Saves all results to JSON and CSV
- ✅ Beautiful web UI with glassmorphism design

## 📁 Project Structure

```
Multilingual_Customer_Support/
├── app.py                      # Flask server (backend + frontend)
├── support_ai.py               # CLI interface
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
├── .env                        # (Optional) OpenAI API key
│
├── data/
│   ├── input.csv              # Sample test data
│   ├── results.json           # Output (JSON format)
│   └── results.csv            # Output (CSV format)
│
├── models/                     # Downloaded AI models (auto-populated)
│   ├── models--facebook--nllb-200-distilled-600M/
│   └── models--distilbert-base-uncased-finetuned-sst-2-english/
│
├── src/
│   ├── language_detector.py   # Language detection
│   ├── translator.py          # NLLB translation
│   ├── sentiment_analyzer.py  # Sentiment analysis
│   ├── category_classifier.py # Issue categorization
│   ├── responder.py           # AI response generation
│   ├── pipeline.py            # Main processing pipeline
│   └── utils.py               # Logging & file operations
│
├── templates/
│   └── index.html             # Web UI
│
└── tests/
    └── test_pipeline.py       # (Future tests)
```

## 🎯 How to Run

### **Option 1: Web Interface (Recommended)**

1. **Start the server:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   ```
   http://127.0.0.1:5000
   ```

3. **Use the dashboard:**
   - Enter customer name
   - Type a message in ANY language
   - Click "Analyze & Respond"
   - See results instantly!

### **Option 2: Command Line Interface**

**Process a single message:**
```bash
python support_ai.py --input "Necesito ayuda con mi factura"
```

**Process a CSV file:**
```bash
python support_ai.py --file data/input.csv
```

## 🧪 Test Cases

### Test 1: Spanish (Billing Issue)
**Input:** `"Necesito ayuda con mi factura, el precio es incorrecto."`

**Expected Output:**
- Language: `es` (Spanish)
- Translation: "I need help with my invoice, the price is incorrect."
- Sentiment: `negative`
- Category: `billing`
- Response: Apology + billing assistance

### Test 2: French (Bug Report)
**Input:** `"L'application plante quand j'essaie de me connecter."`

**Expected Output:**
- Language: `fr` (French)
- Translation: "The application crashes when I try to log in."
- Sentiment: `negative`
- Category: `bug` or `technical`
- Response: Troubleshooting steps

### Test 3: Urdu (Account Issue)
**Input:** `"میری سبسکرپشن خود بخود منسوخ ہو گئی ہے، کیوں؟"`

**Expected Output:**
- Language: `ur` (Urdu)
- Translation: "My subscription was automatically canceled, why?"
- Sentiment: `negative`
- Category: `billing`
- Response: Account investigation

## 🔧 Configuration

### Add OpenAI API (Optional)
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=sk-your-api-key-here
```

Without this, the system uses template-based responses (which still work great!).

## 📊 Output Files

### `data/results.json`
```json
[
  {
    "customer_name": "Juan",
    "original_message": "Necesito ayuda con mi factura",
    "detected_language": "es",
    "translated_message": "I need help with my invoice",
    "sentiment": "negative",
    "issue_category": "billing",
    "ai_response": "I apologize for the inconvenience. I understand you have a billing question...",
    "timestamp": "2025-12-03 17:52:31"
  }
]
```

### `data/results.csv`
Spreadsheet-friendly format for analysis in Excel/Google Sheets.

## 🛠️ Technologies Used

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask (Python) |
| **Frontend** | HTML, CSS, JavaScript |
| **Language Detection** | langdetect |
| **Translation** | Meta NLLB-200 (HuggingFace) |
| **Sentiment Analysis** | DistilBERT SST-2 (HuggingFace) |
| **Categorization** | Rule-based classifier |
| **AI Responses** | OpenAI GPT-3.5 (optional) |

## 🎨 UI Features

- ✨ Glassmorphism design
- 🌈 Gradient backgrounds with animated blobs
- 📱 Fully responsive (mobile-friendly)
- 🎭 Modal error displays (no ugly alerts!)
- 📜 Recent activity history
- ⚡ Real-time processing feedback

## 🐛 Troubleshooting

### "Failed to connect to server"
**Solution:** Make sure `python app.py` is running. Wait 30 seconds for models to load.

### Models taking too long to download
**Solution:** The first run downloads ~1.5GB of models. Be patient! Subsequent runs are instant.

### Sentiment shows "unknown"
**Solution:** The sentiment model is loading. Refresh after 1 minute.

## 📈 Future Enhancements

- [ ] Add conversation history per customer
- [ ] Implement confidence scores for all predictions
- [ ] Add more language mappings for NLLB
- [ ] Fine-tune category classifier with ML
- [ ] Add user authentication
- [ ] Deploy to cloud (Heroku/AWS)

## 🎓 What You Learned

✅ NLP pipeline design
✅ Multi-language translation
✅ Sentiment analysis
✅ Text classification
✅ API integration (OpenAI)
✅ Flask web development
✅ Modern UI/UX design
✅ Model deployment and caching

---

**Built with ❤️ for multilingual customer support**
