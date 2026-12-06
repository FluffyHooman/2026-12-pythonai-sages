def parse(dt):
    for fmt in FORMATS:
        try:
            return datetime.strptime(dt, fmt)
        except ValueError:
            continue

result = [parse(dt) for dt in DATA]

# %% Alternatively
result = map(datetime.strptime, DATA, FORMATS)