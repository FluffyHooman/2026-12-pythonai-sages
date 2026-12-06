class Hero:
    def __init__(self, name, health=None):
        if health is None:
            health = randint(50,100)
        self.name = name
        self.health = health