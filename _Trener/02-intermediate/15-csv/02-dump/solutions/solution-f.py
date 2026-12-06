data = [vars(obj) for obj in DATA]
fieldnames = sorted(set(str(key) for row in data for key in row.keys()))

with open(FILE, mode='wt', newline='\n') as file:
    writer = csv.DictWriter(file, fieldnames)
    writer.writeheader()
    writer.writerows(data)