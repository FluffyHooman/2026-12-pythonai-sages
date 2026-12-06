result = []

def convert(sequence):
    result = []
    for item in sequence:
        value = int(item) if item.isnumeric() else str(item)
        result.append(value)
    return tuple(result)


with open(FILE, mode='rt', encoding='utf-8') as file:
    reader = csv.reader(file, lineterminator='\n')
    result = [convert(row) for row in reader]