def convert(value):
    try:
        return float(value)
    except Exception as err:
        print(err)