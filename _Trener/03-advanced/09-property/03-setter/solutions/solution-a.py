class Point:
    x: int
    y: int
    z: int
    position = property()

    @position.setter
    def position(self, coordinates):
        if not isinstance(coordinates, tuple|list|set):
            raise TypeError
        if len(coordinates) != 3:
            raise ValueError
        self.x, self.y, self.z = coordinates