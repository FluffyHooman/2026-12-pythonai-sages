class UserPermissions:
    pass

class AdminPermissions:
    pass


class Account:
    def __init__(self, permissions=None):
        if permissions is None:
            permissions = []
        self.permissions = permissions