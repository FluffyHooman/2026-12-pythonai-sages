with open(FILE, mode='rt') as file:
    data = file.readlines()

result = []
for line in data:
    firstname, lastname, age = line.strip().split(',')
    age = int(age) if age.isnumeric() else age
    row = (firstname, lastname, age)
    result.append(row)