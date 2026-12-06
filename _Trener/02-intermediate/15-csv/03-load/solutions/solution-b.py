with open(FILE, mode='rt', newline='\n') as file:
    reader = csv.reader(file)
    result = list(reader)