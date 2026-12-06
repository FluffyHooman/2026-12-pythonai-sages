def aslogin(data, user_id):
    for row in data:
        login = row[0]
        uid = int(row[2])
        if uid == user_id:
            return login
    return None