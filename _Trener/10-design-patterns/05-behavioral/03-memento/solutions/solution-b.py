@dataclass(frozen=True)
class State:
    when: datetime = field(default_factory=datetime.now)
    uuid: str = field(default_factory=uuid4)
    data: dict | None = None


@dataclass
class Memento:
    _changelog: list[State] = field(default_factory=list)

    def _commit(self):
        current_state = self.__dict__.copy()
        current_state.pop('_changelog')
        state = State(data=current_state)
        self._changelog.append(state)

    def _rollback(self):
        if not self._changelog:
            raise IndexError('No states to rollback')
        previous_state = self._changelog.pop()
        self.__dict__.update(previous_state.data)


@dataclass
class Account(Memento):
    balance: float = 0.0

    def deposit(self, amount: float) -> None:
        self._commit()
        self.balance += amount

    def undo(self):
        self._rollback()