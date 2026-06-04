class CustomerService:
    def __init__(self):
        pass

    def get_customer_history(self, customer_name: str) -> list:
        print(f"Пошук історії замовлень для: {customer_name}")
        
        return [
            {"order_id": 1, "pizza": "Маргарита", "price": 250},
            {"order_id": 5, "pizza": "Пепероні", "price": 300}
        ]

    def calculate_loyalty_discount(self, order_id: int, promo_code: str) -> float:
        print(f"Перевірка промокоду '{promo_code}' для замовлення №{order_id}")
        
        if promo_code == "VIP_PIZZA":
            return 20.0  
        elif promo_code == "WELCOME":
            return 10.0  
        
        return 0.0  