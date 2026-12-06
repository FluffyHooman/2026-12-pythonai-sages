def asaccounts(records):
    result = []
    for record in records:
        login = record[0]
        uid = int(record[2])
        result.append((login, uid))
    return result