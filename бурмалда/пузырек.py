import random # генерация тестовых данных 
import time # измерение времени выполнения
import copy # резервная копия

def make_data():
    """Генерирует наборы данных A-E ровно так, как указано в задании."""
    random.seed(42)                              #фиксируем
    BASE = [random.randint(0, 9999) for _ in range(5000)]      # 5к случайных чисел
    DATA ={                                      #словарь наборов данных
        "A_random": BASE,                        #А случайные ссылка на базе
        "B_sorted": sorted(BASE),                #Б отсортированные по возрастанию
        "C_reverse": sorted(BASE, reverse=True), #С отсортированные по убыв
        "D_nearly": None,                        #Д почти отсортированные(заполним ниже)
        "E_dups": [random.randint(0, 49) for _ in range(5000)],      # Е всего 50 уникальных знач
    }                                            # конец словаря
    D = sorted(BASE)                             #берем отсортир копию базе
    for _ in range(50):                          #50 случ перестан соседних пар
        i = random.randint(0, len(D) - 2)         # случайная позиция
        D[i], D[i + 1] = D[i + 1], D[i]          #меняем местами соседние элементы
    DATA["D_nearly"] = D                         #сохраняем набор в словарь
    return DATA                                  # возвращаем все наборы


def bubble_sort(a):
    """Наивная пузырьковая сортировка. Возвращает (result, cmp_count, swap_count)."""
    arr = a.copy()                                           # копируем входной список - исходник не портим
    n = len(arr)                                             #длина массива
    cmp_count = 0                                            #счетчик сравнений
    swap_count = 0                                           # счетчик обменов
    for i in range(n - 1):                                   # внешний цикл
        for j in range(n - 1 - i):                           # внутренний цикл
            cmp_count += 1                                   # учитываем очередное срав
            if arr[j] > arr[j + 1]:                          # если левый больше правого нарушение порядка
                arr[j], arr[j + 1] = arr[j + 1], arr[j]      # меняем местами
                swap_count += 1                               #учитываем обмен
    return arr, cmp_count, swap_count                        #возвращаем рез и оба счетчика


def bubble_sort_flag(a):
    """Модификация 1: флаг раннего выхода - если за проход не было обмена, выходим."""
    arr = a.copy()
    n = len(arr)                                             #длина массива
    cmp_count = 0                                            #счетчик сравнений
    swap_count = 0                                           # счетчик обменов
    for i in range(n - 1):                                   # внешний цикл
        swapped = False                                      # флаг был ли обман на проходе
        for j in range(n - 1 - i):                           # внутренний цикл
            cmp_count += 1                                   # учитываем очередное срав
            if arr[j] > arr[j + 1]:                          # если левый больше правого нарушение порядка
                arr[j], arr[j + 1] = arr[j + 1], arr[j]      # меняем местами
                swap_count += 1                              #учитываем обмен
        return arr, cmp_count, swap_count                    #возвращаем рез и оба счетчика

    
def bubble_sort_last_swap(a):
    """Модификация 2: граница последнего обмена (исправлено: right = last_swap - 1)."""
    arr = a.copy()                                           # копируем входной список - исходник не портим
    n = len(arr)                                             #длина массива
    cmp_count = 0                                            #счетчик сравнений
    swap_count = 0                                           # счетчик обменов
    right = n - 1                                            # правая гриница прох вкл
    while right > 0:                                         #пока правая гран не дошла до0
        last_swap = 0                                        #сбрасываем позицию посл обмена
        for j in range(right):                               # 
            cmp_count += 1                                   # учитываем очередное срав
            if arr[j] > arr[j + 1]:                          # нашли нарушение
                arr[j], arr[j + 1] = arr[j + 1], arr[j]      # обме
                swap_count += 1                              #учитываем обмен
                last_swap = j + 1                            #запомин поз куда ушел больший эл
        right = last_swap - 1                                #сужаем правую гран
    return arr, cmp_count, swap_count                        #возвращаем рез и счетчики


def shaker_sort(a):
    """ модификация 3: шейкерная сортировка(чередование напрвалений)."""
    arr = a.copy()                                            #копия входного списка
    left = 0                                                  #левач граница
    right = len(arr) - 1                                      #правая граница
    cmp_count = 0                                             #счетчик сравнений
    swap_count = 0                                            #счетчик обменов
    while left < right:                                       #пока границы не сомкнулись
        #слева направо 
        for j in range(left, right):                          # слева направо
            cmp_count += 1                                    #учитываем сравнения
            if arr[j] >arr[j + 1]:                            #нарушение порядка
                arr[j], arr[j + 1] = arr[j + 1], arr[j]       #обмен
                swap_count += 1                               #учитываем обмен
        right -= 1                                            #правый конец стал отсортирован
        # справа налево
        for j in range(right, left, -1):                      #справа налево
            cmp_count += 1                                    #учитываем сравнения
            if arr[j - 1] > arr[j]:                           #нарушение
                arr[j - 1], arr[j] = arr[j], arr[j - 1]       #обмен
                swap_count += 1                               #учитываем обмен
        left += 1                                             #левый конец стал отсортирован
    return arr, cmp_count, swap_count                         #возвращаем результат и счетчики


def counting_sort(a):
    """Модификация 4: сортировка подсчетом (для малого числа уникальных значений)."""
    arr = a.copy()                                           # копия входного списка
    if not arr:                                              # пустой массив
        return arr, 0, 0                                     # сразу возвращаем пустой результат
    mn = min(arr)                                            #  миним для сдвига индек
    mx = max(arr)                                            # макс для размера массива счетчиков
    size = mx - mn + 1                                       # число возможных знач
    counts = [0] * size                                      # массив счетсчиков
    cmp_count = 0                                            # у подсчетной сортировки нет попарных сравнений
    swap_count = 0                                           # и нет обменов
    for x in arr:                                            # проходим по всем элементам
        counts[x - mn] +=1                                   #увеличиваем счетчик для знач х
    idx = 0                                                  # индекс для записи в резул
    for v, c in enumerate(counts):                           #проходим по всем возможным знач
        for _ in range(c):                                   # с раз запис знач
            arr[idx] = v + mn                                # заполняем рез
            idx += 1                                         # сдвигаем индекс
    return arr, cmp_count, swap_count                        # возвращаем рез и 0ые счетчики

def measure(fn, arr):
    """Запуск сортировки на копии, возврат (result, cmp, swap, time_sec)."""
    t0 = time.perf_counter()                                 #засекаем время до запуска
    result, cmp_c, swap_c = fn(arr)                          #запускаем сортировку(внутри она сама делаем копи)
    t1 = time.perf_counter()                                 #засекаем время после
    return result, cmp_c, swap_c, t1 - t0                    # возвращ 4 знач


def check_correctness(DATA):
    """Проверяет, что базавая сортировка корректна на всех наборах."""
    print("=" * 70)                                          #декаротивная линия
    print("самопроверка корректности (базовая версия)")      #заголовок
    print("=" * 70)                                          #декаративная линия 
    all_ok = True                                            # флаг все ли хорошо
    for name, arr in DATA.items():                           #идем по всем наборам
        ref = sorted(arr)                                    # эталон встроенная сортировка
        res, _, _ = bubble_sort(arr)                         # сортировка наша(счетчики не нуж)
        ok = (res == ref)                                    #совпало?
        all_ok &= ok                                         # накапливаем общий рез
        print(f" {name:12s} -> {'OK' if ok else 'FAIL'}")    # печатаем статус
    print(f"Итог: {'все наборы отсортированы верно' if all_ok else 'ЕСТЬ ОШИБКИ'}\n")  # итог
    return all_ok                                            # возвращаем правда лож


def expected_comparisons(n):
    """Ожидаемое число сравнений наивной версии: n*(n-1)/2."""
    return n * (n - 1) // 2                                  # формула суммы 1+2+...(n-1)


def print_base_table(DATA):
    """Печатает таблицу измерений базовой сортировки и возвращает рузультаты."""
    print("=" * 70)                                         # линия
    print("часть 1. Базовая пузырьковая сортировка")        # заголовок
    print("=" * 70)                                         # линия
    n = len(DATA["A_random"])                               # размер массивов
    exp = expected_comparisons(n)                           # ожидаемое число сравнений
    print(f"n = {n}, щжидаемой число сравнений(наивная версия) = n*(n-1)/2 = {exp}")    # пояснение
    print()                                                 # пустая страка
    print(f"{'Набор':12s} | {'cmp':>10s} | {'swap':>10s} | {'time, s':>10s} | {'совпало с ожидан.?':>18s}")   # шапка
    print("-" * 70)                                         # разделитель
    results = {}                                            #сюда соберем результаты
    for name, arr in DATA.items():                          # идем по всем наборам
        res, cmp_c, swap_c, t = measure(bubble_sort, arr)   # запускаем базовую сортировку
        match = "да" if cmp_c == exp else "нет"             # совпало ли с ожиданием
        results[name] = (cmp_c, swap_c, t)                  #сохраняем тройку
        print(f"{name:12s} | {cmp_c:10d} | {swap_c:10d} | {t:10.4f} | {match:>18s}")   # печатаем строку
    print()                                                 # пустая строка
    return results                                          # возвращаем словарь рез


def print_modification_tables(DATA, base_results):
    """Для каждой модификации печатает сравнение с базовой версией."""
    mods = [                                                                  #список модификаций
        ("Модификация 1: флаг раннего выхода", bubble_sort_flag),             #мод1
        ("Модификация 2: граница последнего обмена", bubble_sort_last_swap),  #мод2
        ("Модификация 3: шейкерная сортировка", shaker_sort),                 #мод3
        ("Модификация 4: сортировка подсчетом", counting_sort),               #мод4
    ]                                                                         #конец
    for title, fn in mods:                                                    #идем по модиф
        print("=" * 70)                                                       # линия
        print(title)                                                          #заголовок модиф
        print("=" * 70)                                                       #линия
        print(f"{'Набор':12s} | {'cmp_base':>10s} | {'cmp_mod':>10s} | "      #шапка1
              f"{'swap_base':>10s} | {'swap_mod':>10s} | "                    #шапка2
              f"{'t_base':>10s} | {'t_mod':>10s}")                            #шапка3
        print("-" * 90)                                                       #разделитель
        for name, arr in DATA.items():                                        #идем по наборам
            _, cmp_m, swap_m, t_m = measure(fn, arr)                          #измеряем модиф
            cmp_b, swap_b, t_b = base_results[name]                           #берем баз знач
            print(f"{name:12s} | {cmp_b:10d} | {cmp_m:10d} | "                #печатаем строку 1
                  f"{swap_b:10d} | {swap_m:10d} | "                           #2
                  f"{t_b:10.4f} | {t_m:10.4f}")                               #3
        print()                                                               #пустая строка

def main():
    """Точка входа: генерирует данные, запускает все измерения и печатает ответы."""
    DATA = make_data()                                     # генерируем наборы A–E
    ok = check_correctness(DATA)                           # проверяем корректность базовой сортировки
    if not ok:                                             # если что-то не так —
        print("Внимание: самопроверка не пройдена!")       # предупреждаем
    base_results = print_base_table(DATA)                  # печатаем таблицу базовой версии
    print_modification_tables(DATA, base_results)          # печатаем таблицы всех модификаций
    print("=" * 70)                                        # линия
    print("Готово.")                                       # финальное сообщение



if __name__ == "__main__":                                 # стандартная проверка «главного модуля»
    main()                                                 # запускаем main()