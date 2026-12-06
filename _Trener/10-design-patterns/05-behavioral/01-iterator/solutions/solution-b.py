@dataclass
class User:
    firstname: str
    lastname: str
    groups: list[Group] | None = None

    def __iter__(self):
        self._current = 0
        return self

    def __next__(self):
        if self._current >= len(self.groups):
            raise StopIteration
        result = self.groups[self._current]
        self._current += 1
        return result