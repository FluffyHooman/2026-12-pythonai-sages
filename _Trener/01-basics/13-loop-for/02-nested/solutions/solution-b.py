data = []
for row in DATA[1:]:
    age = row[-1]
    data.append(age)

result = sum(data) / len(data)