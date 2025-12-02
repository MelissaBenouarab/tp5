from CarBuilder import CarBuilder

class CustomCarBuilder(CarBuilder):
    def _add_engine(self):
        self.car.add("Standard Engine")

    def add_gps(self):
        self.car.add("GPS System")

    def add_sunroof(self):
        self.car.add("Sunroof")

    def add_air_conditioning(self):
        self.car.add("Air Conditioning")

    def add_airbags(self):
        self.car.add("Extra Airbags")
