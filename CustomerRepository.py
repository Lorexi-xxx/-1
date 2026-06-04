import sqlite3

class CustomerRepository:
    def __init__(self, db_path="pizzeria.db"):
        self.db_path = db_path

    def get_history_by_name(self, name):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT * FROM order_history WHERE customer_name = ?", (name,))
            return cursor.fetchall()

    def calculate_discount(self, order_id, promo):
        if promo == "PIZZA2026":
            return 0.10
        return 0.0