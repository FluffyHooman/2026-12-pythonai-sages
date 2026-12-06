def convert(value):
    try:
        float(value)
    except Exception:
        return False
    else:
        return True
    finally:
        print('done')