class Validator:
    min: float
    max: float

    def __set_name__(self, cls, name):
        self.name = name

    def __get__(self, instance, cls):
        return instance.__dict__[self.name]

    def __delete__(self, instance):
        instance.__dict__[self.name] = None

    def __set__(self, instance, value):
        if not (self.min <= value <= self.max):
            raise ValueError(f'{self.name} is not between {self.min} and {self.max}')
        instance.__dict__[self.name] = value


class Latitude(Validator):
    min = -90.0
    max = 90.0

class Longitude(Validator):
    min = -180.0
    max = 180.0

class Elevation(Validator):
    min = -10994.0
    max = 8848.0

@dataclass
class GeographicCoordinate:
    latitude: float = Latitude()
    longitude: float = Longitude()
    elevation: float = Elevation()