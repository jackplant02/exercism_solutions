class SpaceAge:
    SECONDS_IN_EARTH_YEAR = 31557600
    MERCURY_CONST = 0.2408467
    VENUS_CONST = 0.61519726
    MARS_CONST = 1.8808158
    JUPITER_CONST = 11.862615
    SATURN_CONST = 29.447498
    URANUS_CONST = 84.016846
    NEPTUNE_CONST = 164.79132

    def __init__(self, seconds):
        self.seconds = seconds

    def on_earth_no_round(self):
        return self.seconds / self.SECONDS_IN_EARTH_YEAR

    def on_earth(self):
        return round(self.on_earth_no_round(), 2)

    def on_mercury(self):
        return round(self.on_earth_no_round() / self.MERCURY_CONST, 2)

    def on_venus(self):
        return round(self.on_earth_no_round() / self.VENUS_CONST, 2)

    def on_mars(self):
        return round(self.on_earth_no_round() / self.MARS_CONST, 2)

    def on_jupiter(self):
        return round(self.on_earth_no_round() / self.JUPITER_CONST, 2)

    def on_saturn(self):
        return round(self.on_earth_no_round() / self.SATURN_CONST, 2)

    def on_uranus(self):
        return round(self.on_earth_no_round() / self.URANUS_CONST, 2)

    def on_neptune(self):
        return round(self.on_earth_no_round() / self.NEPTUNE_CONST, 2)
