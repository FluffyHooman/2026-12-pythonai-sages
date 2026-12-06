from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


pd.set_option('display.width', 200)
pd.set_option('display.max_columns', 15)
pd.set_option('display.max_rows', 100)
pd.set_option('display.min_rows', 100)
pd.set_option('display.max_seq_items', 100)


DATA = Path(__file__).parent / 'data.csv'

## Plot top 10 countries by GDP per capita
top10 = (
    pd
    .read_csv(DATA, index_col=0)
    .sort_values('percapita', ascending=False)
    .head(10)
    .loc[:, 'percapita']
    .sort_values()
)

plot = top10.plot(
    kind='barh',
    title='Top 10 countries by GDP per capita',
    xlabel='GDP per capita (USD)',
    ylabel='Country',
    figsize=(10, 6),
    color='blue',
    legend=True,
)

labels = [f'{value:,.0f} USD' for value in top10.values]
plot.bar_label(plot.containers[0], labels=labels, padding=4)


def compact_number(value, _position):
    abs_value = abs(value)
    if abs_value >= 1_000_000_000:
        return f'{value / 1_000_000_000:.1f}B'
    if abs_value >= 1_000_000:
        return f'{value / 1_000_000:.1f}M'
    if abs_value >= 1_000:
        return f'{value / 1_000:.0f}k'
    return f'{value:.0f}'


plot.xaxis.set_major_formatter(FuncFormatter(compact_number))

avg = top10.mean()
plot.axvline(avg, color='red', linestyle='--', label=f'Average: {avg:.2f} USD')
plot.annotate(
    f'Average: {avg:,.0f} USD',
    xy=(avg, 0),
    xycoords=('data', 'axes fraction'),
    xytext=(6, 8),
    textcoords='offset points',
    color='red',
    ha='left',
    va='bottom',
    bbox={'facecolor': 'white', 'edgecolor': 'red', 'alpha': 0.7},
)

plt.tight_layout()
# plt.show()
# plt.savefig('result.png', dpi=300)
