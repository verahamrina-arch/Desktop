numbers = [3, 8, 15, 22, 7, 10, 0, 41]
even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print(" чётные числа:", even_numbers)
print("Количество:", len(even_numbers))
