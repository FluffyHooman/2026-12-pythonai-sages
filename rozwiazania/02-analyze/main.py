import pandas as pd


DATA = 'https://python3.info/_static/phones-pl.csv'

result = (
    pd
    .read_csv(DATA, parse_dates=['datetime'])
    .assign(year=lambda df: df['datetime'].dt.year)
    .assign(month=lambda df: df['datetime'].dt.month)
    .query('item == "call"')
    .groupby(['year', 'month'])['duration']
    .sum()
)

print(result)
# year  month
# 1999  10       16309.0
#       11       16780.0
#       12       14861.0
# 2000  1        18705.0
#       2        11019.0
#       3        14647.0
# Name: duration, dtype: float64
