header = tuple(vars(DATA[0]).keys())
rows = [tuple(vars(row).values()) for row in DATA]

with open(FILE, mode='wt', encoding='utf-8') as file:
    writer = csv.writer(file, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)