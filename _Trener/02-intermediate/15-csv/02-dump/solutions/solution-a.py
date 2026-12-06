with open(FILE, mode='wt', newline='\n') as file:
    writer = csv.writer(file)
    writer.writerow(DATA)