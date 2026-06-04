from datetime import datetime

class Order:
    def __init__(self, order_id: int, customer_name: str, pizza_id: int, staff_id: int, total_price: float):
        self.order_id = order_id
        self.customer_name = customer_name 
        self.pizza_id = pizza_id           
        self.staff_id = staff_id           
        self.total_price = total_price
        self.order_date = datetime.now()
        self.status = "Прийнято"