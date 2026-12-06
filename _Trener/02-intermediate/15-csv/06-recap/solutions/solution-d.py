with open(FILE, mode='rt', encoding='utf-8') as file:
    reader = csv.reader(file, lineterminator='\n')
    nrows, nvalues, *group_names = next(reader)
    groups = dict(enumerate(group_names))
    result = [(fn,ln,groups[int(gid)]) for fn,ln,gid in reader]