split = int(len(rows) * RATIO)
train = rows[:split]
test = rows[split:]