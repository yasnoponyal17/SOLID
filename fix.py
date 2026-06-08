from abc import ABC, abstractmethod

# 1. Создаем интерфейс для стратегии доставки
class ShippingStrategy(ABC):
    @abstractmethod
    def get_cost(self, total_amount: float) -> float:
        pass

# 2. Реализуем конкретные типы доставки как отдельные классы
class StandardShipping(ShippingStrategy):
    def get_cost(self, total_amount: float) -> float:
        return 5.0

class ExpressShipping(ShippingStrategy):
    def get_cost(self, total_amount: float) -> float:
        return 15.0

class InternationalShipping(ShippingStrategy):
    def get_cost(self, total_amount: float) -> float:
        return 50.0 + (total_amount * 0.1)

# 3. Класс калькулятора теперь закрыт для изменений
class ShippingCostCalculator:
    def calculate_cost(self, total_amount: float, strategy: ShippingStrategy) -> float:
        return strategy.get_cost(total_amount)