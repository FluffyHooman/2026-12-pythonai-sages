data = []
for row in DATA:
    age = row['age']
    data.append(age)

result = sum(data) / len(data)