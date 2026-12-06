@dataclass
class Address:
    street: Optional[str]
    city: str
    postcode: Optional[int]
    region: str
    country: str


@dataclass
class Astronaut:
    firstname: str
    lastname: str
    addresses: list[Address] = field(default_factory=list)