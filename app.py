from flask import Flask, request, jsonify
from models import Customer, Account
from exceptions import InsufficientFundsError, InvalidAmountError

app = Flask(__name__)

accounts = {}  # In-memory storage


@app.route("/create_account", methods=["POST"])
def create_account():
    data = request.json

    customer = Customer(
        customer_id=data["customer_id"],
        name=data["name"]
    )

    account = Account(
        account_number=data["account_number"],
        customer=customer,
        balance=data.get("initial_balance", 0)
    )

    accounts[account.account_number] = account

    return jsonify({
        "message": "Account created successfully",
        "account_number": account.account_number,
        "balance": account.balance
    })


@app.route("/deposit", methods=["POST"])
def deposit():
    data = request.json
    account = accounts.get(data["account_number"])

    if not account:
        return jsonify({"error": "Account not found"}), 404

    try:
        account.deposit(data["amount"])
        return jsonify({
            "message": "Deposit successful",
            "balance": account.balance
        })
    except InvalidAmountError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/withdraw", methods=["POST"])
def withdraw():
    data = request.json
    account = accounts.get(data["account_number"])

    if not account:
        return jsonify({"error": "Account not found"}), 404

    try:
        account.withdraw(data["amount"])
        return jsonify({
            "message": "Withdrawal successful",
            "balance": account.balance
        })
    except (InvalidAmountError, InsufficientFundsError) as e:
        return jsonify({"error": str(e)}), 400


@app.route("/balance/<account_number>", methods=["GET"])
def get_balance(account_number):
    account = accounts.get(account_number)

    if not account:
        return jsonify({"error": "Account not found"}), 404

    return jsonify({
        "account_number": account.account_number,
        "customer": account.customer.name,
        "balance": account.balance
    })


if __name__ == "__main__":
    app.run(debug=True)
