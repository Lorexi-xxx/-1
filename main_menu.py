import tkinter as tk
from tkinter import messagebox, ttk  # Додаємо ttk для таблиць
from Controllers.IngredientController import IngredientController

class MainMenu:
    def __init__(self, role):
        self.root = tk.Tk()
        self.root.title(f"Головне меню - {role}")
        self.root.geometry("600x500")
        
        self.ing_controller = IngredientController()
        tk.Label(self.root, text="УПРАВЛІННЯ СКЛАДОМ ПІЦЕРІЇ", font=("Arial", 14, "bold")).pack(pady=15)

        table_frame = tk.Frame(self.root)
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.tree = ttk.Treeview(table_frame, columns=("Name", "Status"), show="headings")
        self.tree.heading("Name", text="Інгредієнт")
        self.tree.heading("Status", text="Статус залишку")
        self.tree.column("Name", width=250)
        self.tree.column("Status", width=150)
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="🔄 Оновити список", 
                  command=self.load_ingredients, width=20, bg="#e1e1e1").grid(row=0, column=0, padx=5)

        tk.Button(btn_frame, text="❌ Вихід", 
                  command=self.root.quit, width=20).grid(row=0, column=1, padx=5)

        self.load_ingredients()

    def load_ingredients(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        low_items = self.ing_controller.get_low_stock_report()

        if not low_items:
            self.tree.insert("", "end", values=("Всі продукти", "✅ В нормі"))
        else:
            for item in low_items:
                self.tree.insert("", "end", values=(item[0], "⚠️ Потрібно купити"))

    def run(self):
        self.root.mainloop()