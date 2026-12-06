def adults(users):
    for firstname, lastname, age in users:
        if age >= 18:
            yield firstname