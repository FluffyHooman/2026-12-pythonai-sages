def aspasswd(records):
    result = {}
    for record in records:
        login = record[0]
        result[login] = {
            'user_login': record[0],
            'user_password': record[1],
            'user_uid': int(record[2]),
            'user_gid': int(record[3]),
            'user_comment': record[4],
            'user_home': record[5],
            'user_shell': record[6],
            }
    return result