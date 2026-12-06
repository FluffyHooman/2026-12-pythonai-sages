def convert(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        print('Invalid argument')