# SandwichDirector.py
class SandwichDirector:
    """Configure les étapes selon le type de sandwich."""
    def construct(self, builder):
        self.builder = builder

    def shawarma_sandwich(self):
        self.builder.add_meat()
        self.builder.add_sauce()
        self.builder.add_vegetables()

    def ground_meat_sandwich(self):
        self.builder.add_meat()
        self.builder.add_sauce()

    def fried_with_omelet_sandwich(self):
        self.builder.add_meat()
        self.builder.add_omelet()
        self.builder.add_sauce()
