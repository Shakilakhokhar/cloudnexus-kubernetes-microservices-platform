from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "service": "user-service",
        "status": "healthy"
    })


@app.route("/users", methods=["GET"])
def get_users():
    users = [
        {
            "id": 1,
            "name": "shakila",
            "email": "shakila@example.com"
        },
        {
            "id": 2,
            "name": "Sara",
            "email": "sara@example.com"
        }
    ]

    return jsonify(users)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)