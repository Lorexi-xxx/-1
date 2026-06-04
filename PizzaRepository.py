import sqlite3

class PizzaRepository:
    def __init__(self, db_path="pizzeria.db"):
        self.db_path = db_path

    def add(self, name, price):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO pizzas (name, price) VALUES (?, ?)", (name, price))
            conn.commit()
            return True

    def get_all(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, price FROM pizzas")
            return cursor.fetchall()