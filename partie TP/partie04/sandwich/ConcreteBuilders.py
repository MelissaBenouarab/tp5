# ConcreteBuilders.py
from SandwichBuilder import SandwichBuilder

class ShawarmaBuilder(SandwichBuilder):
    def add_meat(self):
        self.sandwich.add("Shawarma meat")

    def add_sauce(self):
        self.sandwich.add("Garlic sauce")

    def add_vegetables(self):
        self.sandwich.add("Cabbage + Tomatoes")


class GroundMeatBuilder(SandwichBuilder):
    def add_meat(self):
        self.sandwich.add("Ground meat")

    def add_sauce(self):
        self.sandwich.add("Harissa sauce")


class FriedWithOmeletBuilder(SandwichBuilder):
    def add_meat(self):
        self.sandwich.add("Fried")

    def add_omelet(self):
        self.sandwich.add("Omelet")

    def add_sauce(self):
        self.sandwich.add("Mayonnaise")
