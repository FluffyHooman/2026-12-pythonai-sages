result = []

for firstname, lastname, age in data:
    name = (firstname, lastname)
    if age >= 18:
        result.append(name)