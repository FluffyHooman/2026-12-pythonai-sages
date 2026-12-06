result = pd.read_excel(
    DATA,
    sheet_name='users',
    names=NAMES,
    usecols=['firstname', 'lastname', 'age', 'email'],
    index_col='email',
    skiprows=1,
)