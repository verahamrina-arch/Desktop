numbers = [1, 3, 3, 7, 9]
is_sorted = True
for i in range(len(numbers) - 1):
    if numbers[i] >numbers[i + 1]:
        is_sorted = False
        break
if is_sorted:
    print("Отсортирован")
else:
    print("Не отсортирован")
    