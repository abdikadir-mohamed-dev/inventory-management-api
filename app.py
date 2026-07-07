from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Mock database
inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brand": "Silk",
        "price": 4.50,
        "stock": 20
    },
    {
        "id": 2,
        "product_name": "Chocolate",
        "brand": "Cadbury",
        "price": 2.00,
        "stock": 15
    }
]
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item)
    return jsonify({"message": "Item not found"}), 404

@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json()

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data["product_name"],
        "brand": data["brand"],
        "price": data["price"],
        "stock": data["stock"]
    }

    inventory.append(new_item)

    return jsonify(new_item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:
            item["product_name"] = data.get("product_name", item["product_name"])
            item["brand"] = data.get("brand", item["brand"])
            item["price"] = data.get("price", item["price"])
            item["stock"] = data.get("stock", item["stock"])

            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return jsonify({"message": "Item deleted successfully"})

    return jsonify({"message": "Item not found"}), 404


@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    headers = {
        "User-Agent": "InventoryManagementApp/1.0 (student@example.com)"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("status") == 1:
            product = data.get("product", {})

            return jsonify({
                "product_name": product.get("product_name", "N/A"),
                "brand": product.get("brands", "N/A"),
                "ingredients": product.get("ingredients_text", "N/A")
            })

        return jsonify({"message": "Product not found"}), 404

    except requests.exceptions.RequestException as e:
        return jsonify({
            "message": "API request failed",
            "error": str(e)
        }), 500
if __name__ == "__main__":
    app.run(debug=True)