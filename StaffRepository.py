import sqlite3

class StaffRepository:
    def __init__(self, db_path="pizzeria.db"):
        self.db_path = db_path
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS staff (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    password TEXT,
                    role TEXT
                )
            """)
            cursor = conn.execute("SELECT COUNT(*) FROM staff")
            if cursor.fetchone()[0] == 0:
                conn.execute("INSERT INTO staff (username, password, role) VALUES ('admin', '1234', 'Admin')")
                conn.commit()

    def authenticate(self, username, password):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT role FROM staff WHERE username = ? AND password = ?", (username, password))
            result = cursor.fetchone()
            return result[0] if result else None

    def assign_task(self, order_id, staff_id):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("UPDATE orders SET cook_id = ? WHERE id = ?", (staff_id, order_id))
            conn.commit()
            return True

    def get_stats(self, staff_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM orders WHERE cook_id = ?", (staff_id,))
            count = cursor.fetchone()[0]
            return {"completed_orders": count}