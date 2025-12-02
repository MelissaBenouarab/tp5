from CarBuilder import CarBuilder

class BasicCarBuilder(CarBuilder):
    def _add_engine(self):
        self.car.add("Standard Engine")
