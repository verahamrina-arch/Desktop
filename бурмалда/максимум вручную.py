numbers = [17, -4, 32, 8, 32, 0, 15]
maximum = numbers[0]
max_index = 0
for i in range(len(numbers)):
    if numbers[i] > maximum:
        maximum = numbers[i]
        max_index = i
print("Максимум", maximum)
print("Индекс", max_index)
