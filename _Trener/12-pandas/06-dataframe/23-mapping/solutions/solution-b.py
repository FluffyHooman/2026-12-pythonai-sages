result = (
    pd
    .read_csv(DATA)
    .replace({'birthdate': MONTHS_PLEN}, regex=True)
    .astype({'birthdate': 'datetime64[ns]'})
)