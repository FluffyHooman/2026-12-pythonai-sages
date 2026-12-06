class Point:
    x: int
    y: int
    z: int
    position = property()

    @position.deleter
    def position(self):
        self.x = None
        self.y = None
        self.z = None