from flask import Flask, render_template, request, jsonify, send_file, abort
from src.pipeline import SupportPipeline
import os
import json

app = Flask(__name__)

# Initialize pipeline once when server starts
# This avoids reloading models on every request
pipeline = SupportPipeline()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    message = data.get('message', '')
    customer_name = data.get('customer_name', 'Web User')
    
    if not message:
        return jsonify({"error": "No message provided"}), 400
    
    result = pipeline.process_message(customer_name, message)
    
    if result:
        return jsonify(result)
    else:
        return jsonify({"error": "Processing failed"}), 500

@app.route('/history')
def history():
    # Read the last 10 results from results.json
    results_file = "data/results.json"
    if os.path.exists(results_file):
        try:
            with open(results_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                # If it's a list, return last 10 reversed
                if isinstance(data, list):
                    return jsonify(data[-10:][::-1])
                return jsonify([])
        except:
            return jsonify([])
    return jsonify([])


@app.route('/download')
def download():
    """Download the saved results as CSV or JSON. Use `?format=csv` or `?format=json`.
    Optionally pass `?limit=N` to limit number of rows returned (most recent).
    """
    results_file_json = "data/results.json"
    results_file_csv = "data/results.csv"
    fmt = request.args.get('format', 'csv').lower()
    limit = request.args.get('limit')

    try:
        if fmt == 'json' and os.path.exists(results_file_json):
            return send_file(results_file_json, as_attachment=True)
        elif fmt == 'csv' and os.path.exists(results_file_csv):
            return send_file(results_file_csv, as_attachment=True)
        else:
            # If requested format doesn't exist, try to fallback
            if os.path.exists(results_file_csv):
                return send_file(results_file_csv, as_attachment=True)
            if os.path.exists(results_file_json):
                return send_file(results_file_json, as_attachment=True)
            abort(404)
    except Exception:
        abort(500)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
