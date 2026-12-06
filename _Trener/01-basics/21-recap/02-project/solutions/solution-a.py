class Dragon:
    def __init__(self, name, position_x=0, position_y=0):
        self.name = name
        self.position_x = position_x
        self.position_y = position_y

    def set_position(self, x, y):
        self.position_x = x
        self.position_y = y

    def get_position(self):
        return self.position_x, self.position_y

    def move(self, left=0, right=0, up=0, down=0):
        self.position_x += right - left
        self.position_y += down - up