class Car:
    """
    Objet voiture contenant une liste d'options.
    """
    def __init__(self):
        self.options = []

    def add(self, option):
        self.options.append(option)

    def show(self):
        print("Car options:", self.options)
