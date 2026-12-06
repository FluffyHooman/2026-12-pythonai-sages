@dataclass
class Address:
    street: str | None
    city: str
    postcode: str | None
    region: str
    country: str


@dataclass
class User:
    firstname: str
    lastname: str
    addresses: list[Address] | None


result = []

for row in DATA:
    addresses = [Address(**addr) for addr in row.pop('addresses')]
    user = User(**row, addresses=addresses)
    result.append(user)