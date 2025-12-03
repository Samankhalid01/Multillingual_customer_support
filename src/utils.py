import logging
import os
import json
import pandas as pd
from datetime import datetime

# Setup logging
LOG_FILE = "process_log.txt"
ERROR_LOG_FILE = "errors.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("SupportAI")

def log_error(message, error):
    """Logs errors to a separate file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(ERROR_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}: {str(error)}\n")
    logger.error(f"{message}: {str(error)}")

def save_results(data, output_format="json"):
    """Saves processed data to JSON or CSV."""
    try:
        if output_format == "json":
            output_file = "data/results.json"
            # Load existing data if file exists
            if os.path.exists(output_file):
                with open(output_file, "r", encoding="utf-8") as f:
                    try:
                        existing_data = json.load(f)
                        if not isinstance(existing_data, list):
                            existing_data = [existing_data]
                    except json.JSONDecodeError:
                        existing_data = []
            else:
                existing_data = []
            
            existing_data.append(data)
            
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(existing_data, f, indent=4, ensure_ascii=False)
                
        elif output_format == "csv":
            output_file = "data/results.csv"
            df = pd.DataFrame([data])
            if os.path.exists(output_file):
                df.to_csv(output_file, mode='a', header=False, index=False, encoding="utf-8")
            else:
                df.to_csv(output_file, mode='w', header=True, index=False, encoding="utf-8")
        
        logger.info(f"Results saved to {output_file}")
        
    except Exception as e:
        log_error("Failed to save results", e)
