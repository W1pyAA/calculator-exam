from flask import Flask, request, jsonify

app = Flask(__name__)

def calculate_credit_interest(amount: float, annual_rate: float) -> float:
    if amount < 0:
        raise ValueError("Credit amount cannot be less than 0")
    if annual_rate < 0:
        raise ValueError("Annual rate cannot be less than 0")
    return round(amount * (annual_rate / 100.0), 2)

@app.route("/")
def index():
    amount = request.args.get("amount", default=10000, type=float)
    rate = request.args.get("rate", default=12, type=float)
    try:
        interest = calculate_credit_interest(amount, rate)
        return jsonify({
            "student": "Adamchuk Yaroslav Anatoliiovych",
            "amount": amount,
            "annual_rate": rate,
            "interest": interest
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    print("Author: Adamchuk Yaroslav Anatoliiovych")
    app.run(host="0.0.0.0", port=5000)
