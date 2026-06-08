class Order:
    def __init__(self, total_amount: float, shipping_type: str):
        self.total_amount = total_amount
        self.shipping_type = shipping_type


class ShippingCostCalculator:
    def calculate_cost(self, order: Order) -> float:
        if order.shipping_type == "Standard":
            return 5.0
        elif order.shipping_type == "Express":
            return 15.0
        else:
            return 0.0