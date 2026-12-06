def is_pesel_woman(pesel):
    gender_digit = int(pesel[-2])
    return gender_digit % 2 == 0