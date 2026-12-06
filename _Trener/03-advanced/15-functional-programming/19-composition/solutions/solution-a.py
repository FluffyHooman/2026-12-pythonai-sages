numbers = range(1,10)
squares = map(square, numbers)
evens = filter(even, squares)
result = reduce(product, evens)