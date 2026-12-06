@dataclass
class User:
    firstname: str
    lastname: str
    age: int
    AGE_MIN: ClassVar[int] = 0
    AGE_MAX: ClassVar[int] = 130