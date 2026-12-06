def function(data: list, age_limit: str):
    result = []
    for firstname, lastname, age in data:
        if age >= age_limit:
            result.append(firstname)
    return result


def generator(data: list, age_limit: str):
   for firstname, lastname, age in data:
        if age >= age_limit:
            yield firstname