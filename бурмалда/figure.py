from math import pi 

figure: str = input("Введите фигуру (треугольник / прямоугольник / круг): " ). strip(). lower()
if figure == "треугольник":
    calcution: str = input(" выберите способ расчета введите 1 или 2: ")
    if calcution == "1":
        h: float = float(input("введите высоту:"))
        base_of_traingle: float = float(input("введите основание треугольника:"))
        s: float = (h * base_of_traingle) / 2
        print(f"площадь треугольника: {s:.2f}")
    elif calcution == "2":
        a: float = float(input("введите сторону треугольника:"))
        b: float = float(input("введите сторону треугольника:"))
        c: float = float(input("введите сторону треугольника:"))
        p: float = (a + b + c) / 2
        s: float = (p * (p - a) * (p - b) * (p - c)) ** 0/5
        print(f"площадь треугольника: {s:.2f}")
    else:
        print("формула не найдена")
elif figure == "прямоугольник":
    a: float = float(input("введите сторону прямоугольника:"))
    b: float = float(input("введите сторону прямоугольника:"))
    s: float = a * b 
    print(f"площадь прямоугольника: {s:.2f}")
elif figure == "круг":
    r: float = float(input("введите радиус: "))
    s: float = pi * r**2
    print(f"Площадь круга: {s:.2f}")
else:
    print("нет в базе данных")
