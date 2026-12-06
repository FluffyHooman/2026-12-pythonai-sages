def result(age):
    if type(age) not in (int, float):
        raise TypeError

    if not 0 <= age <= 135:
        raise ValueError

    if age < 18:
        raise PermissionError