@dataclass
class Address:
    street: str
    city: str
    postcode: str
    region: str
    country: str


@dataclass
class User:
    firstname: str
    lastname: str
    addresses: list[Address]