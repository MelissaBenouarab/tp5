# SandwichBuilder.py
from Sandwich import Sandwich

class SandwichBuilder:
    """Classe abstraite définissant les étapes de création d’un sandwich."""
    def __init__(self):
        self.sandwich = Sandwich()

    def add_meat(self):
        pass

    def add_sauce(self):
        pass

    def add_vegetables(self):
        pass

    def add_omelet(self):
        pass
