fieldnames = list(DATA.keys())

with open(FILE, mode='wt', newline='\n') as file:
    writer = csv.DictWriter(file, fieldnames)
    writer.writeheader()
    writer.writerow(DATA)