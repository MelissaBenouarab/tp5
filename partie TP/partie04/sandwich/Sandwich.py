# Sandwich.py
class Sandwich:
    """Produit complexe : le sandwich à construire."""
    def __init__(self):
        self.ingredients = []

    def add(self, ingredient):
        self.ingredients.append(ingredient)

    def show(self):
        print("Sandwich :", self.ingredients)
