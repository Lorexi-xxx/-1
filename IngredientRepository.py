import sqlite3

class IngredientRepository:
    def __init__(self, db_path="pizzeria.db"):
        self.db_path = db_path

    def get_quantity(self, ingredient_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT quantity FROM ingredients WHERE id = ?", (ingredient_id,))
            result = cursor.fetchone()
            return result[0] if result else 0

    def update_quantity(self, ingredient_id, count):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("UPDATE ingredients SET quantity = ? WHERE id = ?", (count, ingredient_id))
            conn.commit()
            return True

    def get_low_items(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT name FROM ingredients WHERE quantity < 5")
            return cursor.fetchall()