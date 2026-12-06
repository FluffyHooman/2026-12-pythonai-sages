@dataclass
class Date:
    year: int
    month: int
    day: int

    def copy(self):
        return Date(
            year = self.year,
            month = self.month,
            day = self.day
        )