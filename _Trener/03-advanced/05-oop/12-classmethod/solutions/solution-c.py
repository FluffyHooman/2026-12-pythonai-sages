class Account:
    def __init__(self, username, password, uid, gid, comment, home, shell):
        self.username = username
        self.password = password
        self.uid = uid
        self.gid = gid
        self.comment = comment
        self.home = home
        self.shell = shell

    @classmethod
    def from_passwd(cls, line: str):
        username, password, uid, gid, comment, home, shell = line.split(':')
        return cls(username, password, int(uid), int(gid), comment, home, shell)


class SystemAccount(Account):
    pass


class UserAccount(Account):
    pass