data = StringIO(DATA)
result = pd.read_table(
    data,
    delimiter=r'\s*\|\s*',
    engine='python',
    skiprows=3,
    usecols=[1, 2, 3],
    names=['firstname', 'lastname', 'age'],
)