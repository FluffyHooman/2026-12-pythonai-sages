with open(FILE, mode='rt', newline='\n') as file:
    reader = csv.DictReader(file)
    result = next(reader)