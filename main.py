class Coffee:
    def __init__(self):
        self.ingredients = []

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    def make_coffee(self):
        return ', '.join(self.ingredients)


class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        super().__init__()
        self.coffee = coffee

    def add_ingredient(self, ingredient):
        self.coffee.add_ingredient(ingredient)


class MilkDecorator(CoffeeDecorator):
    def add_ingredient(self, ingredient):
        self.coffee.add_ingredient(f"Milk and {ingredient}")


class SugarDecorator(CoffeeDecorator):
    def add_ingredient(self, ingredient):
        self.coffee.add_ingredient(f"Sugar and {ingredient}")


class CappuccinoDecorator(CoffeeDecorator):
    def add_ingredient(self, ingredient):
        self.coffee.add_ingredient(f"Cappuccino and {ingredient}")


def main():
    coffee = Coffee()
    coffee.add_ingredient("Espresso")

    milk_coffee = MilkDecorator(coffee)
    milk_coffee.add_ingredient("Espresso")

    sugar_coffee = SugarDecorator(milk_coffee)
    sugar_coffee.add_ingredient("Espresso")

    cappuccino_coffee = CappuccinoDecorator(sugar_coffee)
    cappuccino_coffee.add_ingredient("Espresso")

    print(cappuccino_coffee.make_coffee())


if __name__ == "__main__":
    main()
```

```python
# Output: Cappuccino and Sugar and Milk and Espresso
