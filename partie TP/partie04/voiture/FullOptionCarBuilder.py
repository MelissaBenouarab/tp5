from CarBuilder import CarBuilder

class FullOptionCarBuilder(CarBuilder):
    def _add_engine(self):
        self.car.add("Power Engine")

    def _add_air_conditioning(self):
        self.car.add("Air Conditioning")

    def _add_gps(self):
        self.car.add("GPS System")

    def _add_sunroof(self):
        self.car.add("Sunroof")

    def _add_airbags(self):
        self.car.add("Extra Airbags")
