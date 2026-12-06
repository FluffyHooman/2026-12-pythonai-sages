grades = []

while True:
    grade = input('Enter grade: ')
    if not grade:
        break
    grade = float(grade)
    if grade not in GRADE_SCALE:
        print(f'Invalid grade. Please enter a grade from the scale: {GRADE_SCALE}')
        continue
    grades.append(grade)

if grades:
    result = sum(grades) / len(grades)
else:
    print('Cannot calculate mean, because there is no grades')