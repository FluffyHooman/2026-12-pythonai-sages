data = np.logical_and(DATA < 50, DATA % 2 == 0)
result1 = data.all()
result2 = data.any()