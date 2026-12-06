header, *lines = DATA.splitlines()
nrows, nvalues, *labels = header.split(',')
result = dict(enumerate(labels))