# Задание про SOLID
## Постановка задачи
Выбрать один из принципов и сформулировать/придумать пример реализации из какой-то предметной области, так, что в этом примере этот принцип нарушается. 

А далее - исправить это нарушение и прокомментировать это исправление. 

## Open/Closed Principle (O)

Принцип открытости-закрытости. Классы должны быть открыты для расширения, но закрыты для изменения.

## Предметная область
Система расчета стоимости доставки из интернет-магазина

## Код с нарушением принципа
```python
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
```

Если мы захотим добавить новый тип доставки, то для этого придется лезть в уже работающий класс ShippingCostCalculator и дописывать к нему новый блок elif. Это плохо тем, что класс может бесконечно разрастаться и его будет сложнее поддерживать и тестировать. То есть класс открыт для изменения, что нарушает принцип открытости/закрытости.

## Исправленный код
```python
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
```

В этом коде при добавлении нового типа доставки мы просто написали новый класс, реализующий интерфейс ShippingStrategy. Старый код никак не был изменен и задействован. То есть мы расширили наш класс, но он не был изменен.

## Дополнительно
В коде с нарушением принципа O также был нарушен принцип Single Responsibility Principle (S), который гласит о том, что каждый класс должен иметь только одну зону ответственности. А в коде класс ShippingCostCalculator взял на себе сразу две обязанности: он знал, какие типы доставок вообще существуют и также считал конкретную стоимость для каждого из этих типов.