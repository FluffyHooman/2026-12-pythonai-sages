class Chatroom:
    def __init__(self):
        self.users = []

    def join(self, user):
        if user not in self.users:
            self.users.append(user)

    def leave(self, user):
        if user in self.users:
            self.users.remove(user)

    def broadcast(self, message):
        for user in self.users:
            user.receive(message)


class User:
    def __init__(self, name):
        self.name = name

    def receive(self, message):
        print(f"{self.name} received: {message}")