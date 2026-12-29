from flask import Flask, jsonify, request

from fee import calculate_fee

app = Flask(__name__)
API_KEY = "demo123"  # Local demo only
quotes = []


@app.post("/quotes")
def create_quote():
    if request.headers.get("X-API-Key") != API_KEY:
        return jsonify(error="Missing or incorrect API key."), 401

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not {"kind", "quantity"} <= data.keys():
        return jsonify(error="Kind and quantity are required."), 400

    kind = data["kind"]
    quantity = data["quantity"]
    try:
        fee = calculate_fee(kind, quantity)
    except ValueError as error:
        return jsonify(error=str(error)), 400

    quote = {"kind": kind, "quantity": quantity, "fee": fee}
    quotes.append(quote)
    return jsonify(quote), 201


@app.get("/quotes")
def view_quotes():
    return jsonify(quotes), 200


if __name__ == "__main__":
    app.run()
