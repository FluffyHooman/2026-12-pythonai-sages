from abc import ABC, abstractmethod


class Language(ABC):
    @abstractmethod
    def hello(self) -> str: ...

    @abstractmethod
    def goodbye(self) -> str: ...


class Polish(Language):
    def hello(self) -> str:
        return 'Cześć'

    def goodbye(self) -> str:
        return 'Do widzenia'


class English(Language):
    def hello(self) -> str:
        return 'Hello'

    def goodbye(self) -> str:
        return 'Goodbye'


class Spanish(Language):
    def hello(self) -> str:
        return 'Buenos Días'

    def goodbye(self) -> str:
        return 'Adiós'


class Translation:
    language: Language

    def __init__(self, language: Language):
        self.language = language

    def hello(self):
        return self.language.hello()

    def goodbye(self):
        return self.language.goodbye()