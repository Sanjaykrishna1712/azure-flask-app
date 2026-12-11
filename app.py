
from flask import Flask, jsonify
import os
app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to Azure Flask Project!</h1>
    <p>My first Python application for Azure App Service.</p>
    <p>Status: Running successfully!</p>
    <p>Deployed automatically using GitHub Actions!</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "azure-flask-app"
    })


@app.route("/api/info")
def app_info():
    return jsonify({
        "application": "Azure Flask App",
        "version": "1.1",
        "environment": os.getenv("APP_ENV", "development")
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
