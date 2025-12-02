class CarDirector:
    """
    Organise la construction du modèle choisi.
    """
    def construct(self, builder):
        self.builder = builder

    def build_basic_car(self):
        self.builder._add_engine()

    def build_full_option(self):
        self.builder._add_engine()
        self.builder._add_air_conditioning()
        self.builder._add_gps()
        self.builder._add_sunroof()
        self.builder._add_airbags()

    def build_custom_car(self, gps=False, sunroof=False, ac=False, airbags=False):
        self.builder._add_engine()

        if gps:
            self.builder.add_gps()
        if sunroof:
            self.builder.add_sunroof()
        if ac:
            self.builder.add_air_conditioning()
        if airbags:
            self.builder.add_airbags()
