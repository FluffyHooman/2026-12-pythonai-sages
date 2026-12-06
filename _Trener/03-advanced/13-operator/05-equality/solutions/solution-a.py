def __eq__(self, other):
        if not isinstance(other, Group):
            return False
        return self.gid == other.gid and self.name == other.name