from flask import Flask, jsonify
from datetime import datetime, timezone
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head><title>DevOps Application</title></head>
    <body style="font-family: Arial; text-align:center; margin-top:100px">
        <h1>Welcome to DevOps CI/CD Project!</h1>
        <h3>Application deployed successfully using Docker and Jenkins.</h3>
        <a href="/health">Check Application Health</a>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

@app.route("/api/info")
def info():
    return jsonify({
        "hostname": socket.gethostname(),
        "environment": os.getenv("APP_ENV", "development")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
