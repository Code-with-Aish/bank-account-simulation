from datetime import datetime
from exceptions import InsufficientFundsError, InvalidAmountError


class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


class Account:
    def __init__(self, account_number, customer, balance=0):
        self.account_number = account_number
        self.customer = customer
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError()

        self.balance += amount
        Transaction.log_transaction(
            self.account_number, "DEPOSIT", amount, self.balance
        )

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError()

        if amount > self.balance:
            raise InsufficientFundsError()

        self.balance -= amount
        Transaction.log_transaction(
            self.account_number, "WITHDRAW", amount, self.balance
        )


class Transaction:
    FILE_NAME = "transactions.txt"

    @staticmethod
    def log_transaction(account_number, transaction_type, amount, balance):
        with open(Transaction.FILE_NAME, "a") as file:
            file.write(
                f"{datetime.now()} | Account: {account_number} | "
                f"Type: {transaction_type} | Amount: {amount} | Balance: {balance}\n"
            )
