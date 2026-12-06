def age(user):
    return user['age']

result = min(DATA, key=age)