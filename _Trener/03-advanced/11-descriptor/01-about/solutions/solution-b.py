@dataclass
class ValueRange:
    min: float = 0
    max: float = 10

    def __set_name__(self, cls, name):
        self.name = name

    def __set__(self, instance, value):
        if not (self.min <= value <= self.max):
            raise ValueError(f'{self.name} is not between {self.min} and {self.max}')
        instance.__dict__[self.name] = value

    def __get__(self, instance, cls):
        return instance.__dict__[self.name]


@dataclass
class User:
    firstname: str
    lastname: str
    age: int = ValueRange(min=0, max=130)
    height: float = ValueRange(min=150, max=220)
    weight: float = ValueRange(min=50, max=150)