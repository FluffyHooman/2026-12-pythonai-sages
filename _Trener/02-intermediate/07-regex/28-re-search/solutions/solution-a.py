def search(pattern):
    result = re.search(pattern, DATA)
    if result is not None:
        return result.span()

result1 = search('Neil Armstrong')
result2 = search('Buzz Aldrin')
result3 = search('Michael Collins')
result4 = search('Alice Apricot')