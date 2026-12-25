numbers = [1, 2, 3, 4]
shifted = [numbers[-1]]
for i in range(len(numbers) - 1):
    shifted.append(numbers[i])
print("Исходный список:", numbers)
print("Список после сдвига:", shifted)
