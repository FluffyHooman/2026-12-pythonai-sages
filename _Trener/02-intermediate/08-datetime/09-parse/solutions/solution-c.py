FORMATS = [
    '%B %dst, %Y',
    '%B %dnd, %Y',
    '%B %drd, %Y',
    '%B %dth, %Y',
]

def convert(string):
    for fmt in FORMATS:
        try:
            return datetime.strptime(string, fmt)
        except ValueError:
            continue

result = [convert(x) for x in DATA]