import os
from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://127.0.0.1:5002"
)

orders = []


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "service": "order-service",
        "status": "healthy"
    })


@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)


@app.route("/orders", methods=["POST"])
def create_order():

    data = request.get_json(silent=True) or {}

    product_id = data.get("product_id")
    quantity = data.get("quantity")
    customer_name = data.get("customer_name")

    if not product_id or not quantity or not customer_name:
        return jsonify({
            "error": "product_id, quantity and customer_name are required"
        }), 400

    try:
        product_id = int(product_id)
        quantity = int(quantity)
    except (ValueError, TypeError):
        return jsonify({
            "error": "product_id and quantity must be numbers"
        }), 400

    if product_id <= 0 or quantity <= 0:
        return jsonify({
            "error": "product_id and quantity must be positive"
        }), 400

    # Communicate with Product Service
    try:
        response = requests.get(
            f"{PRODUCT_SERVICE_URL}/products",
            timeout=5
        )
        response.raise_for_status()
        products = response.json()

    except requests.RequestException:
        return jsonify({
            "error": "Product Service is unavailable"
        }), 503

    # Find requested product
    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({
            "error": "Product not found"
        }), 404

    # Create order
    order = {
        "order_id": len(orders) + 1,
        "customer_name": customer_name,
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": quantity,
        "total_price": product["price"] * quantity,
        "status": "confirmed"
    }

    orders.append(order)

    return jsonify(order), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)
