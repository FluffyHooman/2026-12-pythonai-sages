with open(FILE, mode='rt', newline='\n') as file:
    reader = csv.DictReader(file)
    data = next(reader)

result = User(**data)