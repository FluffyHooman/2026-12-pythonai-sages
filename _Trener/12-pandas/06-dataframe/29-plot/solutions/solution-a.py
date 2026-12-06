plot = result.plot(
    kind='line',
    color='blue',
    title=f'Activity in {WHERE} on {WHEN}',
    xlabel='Hour',
    ylabel='Active',
    yticks=[0,1],
    figsize=(10,5),
)

since = result.index.min()
until = result.index.max()
hours = result.index

plot.set_xlim(since, until)
plot.set_xticks(hours)
plot.set_xticklabels(result.index.strftime('%H:%M'), rotation=45, ha='right')

plot.set_yticklabels(['sleep', 'active'])

plt.tight_layout()
# plt.show()