def age(user):
    return user['age']

result = sorted(DATA, key=age)