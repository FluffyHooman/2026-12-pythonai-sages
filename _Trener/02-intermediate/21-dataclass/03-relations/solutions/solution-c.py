@dataclass
class User:
    firstname: str
    lastname: str
    friend: User | None = None