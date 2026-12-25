grades = [5 ,4, 3, 5, 5, 4, 2]
total = 0
for grade in grades:
    total += grade
average = total / len(grades)
print(" сумма оценок:", total)
print("Средний балл:", round(average, 2))
