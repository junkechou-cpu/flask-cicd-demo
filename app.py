import os

from flask import Flask, jsonify, request

app = Flask(__name__)

APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")


@app.get("/")
def index():
    return jsonify(service="flask-cicd-demo", version=APP_VERSION, status="ok")


@app.get("/health")
def health():
    return jsonify(status="healthy")


@app.get("/add")
def add():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    if a is None or b is None:
        return jsonify(error="参数 a、b 必须是整数"), 400
    return jsonify(result=a + b)


@app.get("/divide")
def divide():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    if a is None or b is None:
        return jsonify(error="参数 a、b 必须是数字"), 400
    if b == 0:
        return jsonify(error="除数不能为 0"), 400
    return jsonify(result=a / b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
