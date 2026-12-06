def convert(value):
    try:
        return float(value)
    except ValueError:
        print('Invalid value')
    except TypeError:
        print('Invalid type')