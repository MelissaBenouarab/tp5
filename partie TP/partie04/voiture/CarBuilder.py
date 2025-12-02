from Car import Car

class CarBuilder:
    """
    Builder abstrait qui définit les étapes possibles.
    """
    def __init__(self):
        self.car = Car()

    def _add_engine(self):
        pass

    def _add_air_conditioning(self):
        pass

    def _add_gps(self):
        pass

    def _add_sunroof(self):
        pass

    def _add_airbags(self):
        pass
