# BusinessLogic/OrderService.py
class OrderService:
    def __init__(self):
        pass

    def create_order(self, data):
        print(f"Сервіс: Обробка замовлення для {data.customer_name}...")
        return 200