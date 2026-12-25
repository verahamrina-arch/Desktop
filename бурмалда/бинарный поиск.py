import math

def read_int(prompt):
    """Чтение целого числа с повторным запросом при ошибке."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")
            
def binary_search(a, b, x):
    """
    Итеративный бинарный поиск числа x в диапозоне [a;b].
    Возвращает количество шагов или -1, если число не найдено."""
    left = a
    right = b
    steps = 0

    while left <= right:
        steps += 1
        mid = (left + right) // 2

        if mid == x:
            print(f"Шаг {steps}: left={left}, right={right}, mid={mid}"
                  f"->Число нейдено!")
            return steps
        elif mid < x:
            print(f"Шаг {steps}: left={left}, right={right}, mid={mid}"
                  f"-> {mid} < {x}, ищем правее")
            left = mid + 1
        else:
            print(f"Шаг {steps}: left={left}, right={right}, mid={mid}"
                  f"-> {mid} < {x}, ищем левее")
            right = mid - 1

    return -1

def binary_search_recursive(a, b, x, left=None, right=None, steps=0):
    """Рекурсивный бинарный поиск числа x в диапозоне [a; b].
    Возвращает количество шагов или -1, если число не найдено."""
    if left is None:
        left = a
    if right is None:
        right = b

    if left > right:
        return -1

    steps += 1
    mid = (left +right) // 2

    if mid == x:
        print(f"Шаг {steps}: left={left}, right={right}, mid={mid}"
              f"-> число найдено!")
        return steps
    elif mid < x:
        print(f"Шаг {steps}: left={left}, right={right}, mid={mid}"
              f"-> {mid} < {x}, ищем левее")
        return binary_search_recursive(a, b, x, left, mid - 1, steps)

def iiner_search(a, b, x):
    """ Линейный поиск числа x в диапозоне [a, b]. Возвращает количество шагов или -1, если число не найдено."""
    steps = 0
    for value in range(a, b + 1):
        steps += 1
        if value == x:
            return steps
    return -1

def guess_number_game():
    """Режим 'Угадай число': программа угадывает число пользователя."""
    print("\n=== Режим'Угадай число' ===")
    a = read_int("Введите нижнюю границу диапозона: ")
    b = read_int("Введите верхнюю границу диапозона: ")
    if a > b:
        print(f"Границы поменяли местами:[{b}; {a}]")
        a, b = b, a

    left, right = a, b
    steps = 0

    print("Загадайте число из диапазона"
          f"[{a}; {b}]и отвечайте: '>' (больше), '<' (меньше), '=' (угадал).")

    while left <= right:
        steps += 1
        mid = (left +right) // 2
        answer = input(f"Ваше число {mid}? (>, <, =): ").strip()

        if answer == "=":
            print(f"Угадал число {mid} за {steps} шагов!")
            return
        elif answer == ">":
            left = mid + 1
        elif answer == "<":
            right = mid - 1
        else:
            print("Некорректный ответ. Введите '>', '<' или '='. ")
            steps -= 1

    print("Вы отвечали противоречиво - число не найдено.")

def search_in_list():
    """Поиск в упорядоченном списке, введённом пользователем."""
    print("\n=== Поиск в упорядоченном списке ===")
    raw = input("Введите число через пробел: ")
    try:
        numbers = list(map(int, raw.split()))
    except ValueError:
        print("Ошибка: все элементы должны быть целыми числами. ")
        return

    if not numbers:
        print("Список пуст.")
        return

    #проверка что список отсортирован
    if numbers != sorted(numbers):
        print("Ошибка: список не отсортирован. Поиск невозможен.")
        return

    x = read_int("Введите искомое число: ")
    left, right = 0, len(numbers) - 1
    steps = 0

    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if numbers[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    print(f"Число {x} не найдено в списке (шагов: {steps}).")

def main():
    """Главная функция программы."""
    print("===Бинарный поиск числа в диапазоне ===")

    #ввод данных с проверкой корректности
    a = read_int("Введите нижнюю границу диапозона: ")
    b = read_int("Введите верзнюю границу диапазона: ")
    x = read_int("Введите искомое число: ")

    #проверка границ если a>b меняем местами
    if a > b:
        print(f"Границ поменяны местами: было [{a}; {b}],"
              f"стало [{b}; {a}]. ")
        a, b = b, a

    #проверка принадлежности числа диапазону
    if not (a <= x <= b):
        print(f"Число {x} не входит в диапазон [{a}; {b}]."
              f"Поиск не выполняется.")
        return
    n = b - a + 1 #Количесство чисел в диапазоне
    max_steps = math.ceil(math.log2(n + 1)) #теоретический максимум

    print("\n--- Интертивный бинарный поиск ---")
    steps_iter = binary_search(a, b, x)

    if steps_iter == -1:
        print(f"Число {x} не найдено.")
    else:
        print(f"\n Число {x} найдено за {steps_iter} шагов.")
        print(f"Теоретический максимум для диапазона из {n} чисел:"
              f"{max_steps} шагов.")

if __name__ == "__main__":
    main()