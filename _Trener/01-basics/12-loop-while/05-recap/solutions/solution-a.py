result = ''

i = 0
until = len(DATA)

while i < until:
    letter = DATA[i]
    result += PL.get(letter, letter)
    i += 1