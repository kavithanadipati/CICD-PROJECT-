from os import getenv

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify(message="Welcome to the DevOps CI/CD project")


@app.route("/health")
def health():
    return jsonify(status="healthy")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(getenv("PORT", "5000")),
        debug=getenv("FLASK_DEBUG", "false").lower() == "true",
    )