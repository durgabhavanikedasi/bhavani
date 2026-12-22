
import os
from flask import Flask, jsonify

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 25},
]

# In-memory storage
cart = {}
orders = []


# Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to Grocery Store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/add_cart/1" >Add Rice to Cart</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/orders" >View Orders</a>
    """


# View all products
@app.route("/products", methods=["GET"])
def view_products():
    return jsonify({"products": products})


# Add product to cart
@app.route("/add_cart/<int:product_id>", methods=["POST"])
def add_cart(product_id):
    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    if product_id in cart:
        cart[product_id]["quantity"] += 1
    else:
        cart[product_id] = {
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "quantity": 1
        }

    return jsonify({
        "message": f"{product['name']} added to cart",
        "cart": list(cart.values())
    }), 200


# View cart
@app.route("/cart", methods=["GET"])
def view_cart():
    items = list(cart.values())
    total = sum(
        item["price"] * item["quantity"]
        for item in items
    )

    return jsonify({
        "cart": items,
        "total": total
    })


# Place order
@app.route("/orders", methods=["POST"])
def place_order():
    if not cart:
        return jsonify({"message": "Cart is empty"}), 400

    items = list(cart.values())

    total = sum(
        item["price"] * item["quantity"]
        for item in items
    )

    order = {
        "order_id": len(orders) + 1,
        "items": items,
        "total": total,
        "status": "Order Confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify({
        "message": "Order placed successfully",
        "order": order
    }), 201


# View all orders
@app.route("/orders", methods=["GET"])
def view_orders():
    return jsonify({"orders": orders})


# Run application
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
