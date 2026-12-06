result = [username
          for line in DATA.splitlines()
          if not line.startswith('#')
          and (values := line.strip().split(':'))
          and (username := values[0])
          and (uid := values[2])
          and int(uid) < 1000]