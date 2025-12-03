import argparse
import pandas as pd
from src.pipeline import SupportPipeline
from src.utils import logger

def main():
    parser = argparse.ArgumentParser(description="Multilingual Customer Support AI")
    parser.add_argument("--input", type=str, help="Single text input message")
    parser.add_argument("--file", type=str, help="Path to CSV file with messages")
    
    args = parser.parse_args()
    
    pipeline = SupportPipeline()
    
    if args.input:
        print("Processing single input...")
        result = pipeline.process_message("Manual User", args.input)
        print("\n--- Result ---")
        print(result)
        
    elif args.file:
        print(f"Processing file: {args.file}")
        try:
            df = pd.read_csv(args.file)
            for _, row in df.iterrows():
                name = row.get("customer_name", "Unknown")
                msg = row.get("message", "")
                ts = row.get("timestamp", None)
                if msg:
                    pipeline.process_message(name, msg, ts)
            print("Batch processing complete. Check data/results.json and data/results.csv")
        except Exception as e:
            logger.error(f"Failed to process file: {e}")
            
    else:
        print("Please provide --input or --file argument.")

if __name__ == "__main__":
    main()
