class Story:
    """
    Représente l'objet complexe en construction.
    """
    def __init__(self):
        self.parts = []

    def add(self, part):
        self.parts.append(part)

    def show(self):
        print(self.parts)
