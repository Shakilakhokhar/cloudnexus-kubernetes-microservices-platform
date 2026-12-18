
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "service": "product-service",
        "status": "healthy"
    })


@app.route("/products", methods=["GET"])
def get_products():
    products = [
        {
            "id": 1,
            "name": "Laptop",
            "price": 75000,
            "category": "Electronics"
        },
        {
            "id": 2,
            "name": "Keyboard",
            "price": 3500,
            "category": "Accessories"
        },
        {
            "id": 3,
            "name": "Mouse",
            "price": 1500,
            "category": "Accessories"
        }
    ]

    return jsonify(products)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
