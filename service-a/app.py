from flask import Flask, jsonify
import requests
import time
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

SERVICE_B_URL = "http://service-b:5001/compute"

@app.route("/process")
def process():
    start = time.time()

    try:
        time.sleep(1.5)

        response = requests.get(SERVICE_B_URL, timeout=2)
        data = response.json()

    except Exception as e:
        logging.error("Error calling service-b")
        return jsonify({"error": "service failure"}), 500

    duration = time.time() - start

    logging.info(f"done in {duration}")
    logging.warning("maybe slow idk")

    return jsonify({
        "result": data,
        "latency": duration
    })

@app.route("/health")
def health():
    return "OK"
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)