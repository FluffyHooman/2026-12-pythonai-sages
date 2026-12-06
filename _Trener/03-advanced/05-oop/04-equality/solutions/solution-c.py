def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        return self.firstname == other.firstname \
           and self.lastname == other.lastname