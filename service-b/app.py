from flask import Flask, jsonify
import random
import time

app = Flask(__name__)

def inefficient_compute(n):
    result = 0

    # O(n^2) bottleneck
    for i in range(n):
        for j in range(n):
            result += i * j

    return result

@app.route("/compute")
def compute():
    # intermittent failure
    if random.random() < 0.3:
        raise Exception("Random crash")

    time.sleep(0.5)

    result = inefficient_compute(300)

    return jsonify({"value": result})

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)