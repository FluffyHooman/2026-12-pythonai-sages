class User:
    __slots__ = ('firstname', 'lastname', 'age')

    def __init__(self, firstname, lastname, age):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

    def __repr__(self):
        clsname = self.__class__.__name__
        values = tuple(myvars(self).values())
        return f'{clsname}{values}'