from flask import Flask, jsonify
import os
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# connect to redis, gracefully handle connection issues
try:
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, decode_responses=True)
    r.ping()
except Exception:
    r = None

app = Flask(__name__)

@app.route("/api")
def api():
    if r:
        try:
            count = r.incr("hits")
        except Exception:
            count = -1
    else:
        count = -1
    return jsonify(message="Hello from backend", hits=int(count))

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

