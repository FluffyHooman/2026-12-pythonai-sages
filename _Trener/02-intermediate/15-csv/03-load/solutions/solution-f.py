with open(FILE, mode='rt', newline='\n') as file:
    reader = csv.DictReader(file)
    data = list(reader)

result = [User(**row) for row in data]