@dataclass
class User:
    firstname: str
    lastname: str
    groups: list[Group]