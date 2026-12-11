from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello DevOps! My application is running inside Docker."

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "python-devops"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
