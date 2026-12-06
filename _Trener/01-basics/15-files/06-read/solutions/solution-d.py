with open(FILE, mode='rt') as file:
    data = file.read()

firstname, lastname, age = data.strip().split(',')
result = (firstname, lastname, int(age))