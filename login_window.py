import tkinter as tk
from tkinter import messagebox
from Controllers.StaffController import StaffController
from Views.main_menu import MainMenu  # Імпортуємо головне вікно

class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Вхід у систему - Pizzeria")
        self.root.geometry("350x250")
        
        self.staff_controller = StaffController()

        tk.Label(self.root, text="Ім'я користувача:", font=("Arial", 10)).pack(pady=(20, 0))
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=5)

        tk.Label(self.root, text="Пароль:", font=("Arial", 10)).pack(pady=(10, 0))
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=5)

        tk.Button(self.root, text="Увійти", command=self.handle_login, width=15).pack(pady=20)

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        role = self.staff_controller.login(username, password)

        if role != "Помилка входу":
            messagebox.showinfo("Успіх", f"Вітаємо, ви увійшли як {role}!")
            self.root.destroy() 
            
            main_app = MainMenu(role)
            main_app.run()
        else:
            messagebox.showerror("Помилка", "Неправильний логін або пароль!")

    def run(self):
        self.root.mainloop()