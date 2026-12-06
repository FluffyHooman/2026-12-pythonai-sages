def adults(users):
    result = []
    for firstname, lastname, age in users:
        if age >= 18:
            result.append(firstname)
    return result