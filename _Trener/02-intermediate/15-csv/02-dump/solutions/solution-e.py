data = vars(DATA)
fieldnames = sorted(data.keys())

with open(FILE, mode='wt', newline='\n') as file:
    writer = csv.DictWriter(file, fieldnames)
    writer.writeheader()
    writer.writerow(data)