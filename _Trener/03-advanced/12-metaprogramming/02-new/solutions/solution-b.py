class Account:
    uid: int
    username: str

    def __new__(cls, uid: int, username: str):
        if uid < 1000:
            return SystemAccount(uid, username)
        else:
            return UserAccount(uid, username)


result = [Account(int(uid), username)
          for line in DATA.splitlines()
          if not line.startswith('#')
          and (record := line.split(':'))
          and (username := record[0])
          and (uid := record[2])]