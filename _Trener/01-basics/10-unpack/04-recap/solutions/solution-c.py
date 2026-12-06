a = TEXT.find(REMOVE)  # 16
b = a + len(REMOVE)  # 35
result = TEXT[:a] + TEXT[b:]