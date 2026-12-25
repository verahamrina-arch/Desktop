year = input ("Введите год:")
if not year.isdigit():
    print("Ошибка: год должен состоять только из цифр . " )
elif len(year) != 4:
    print("Ошибка: год должен быть четырёхзначным . " )
else:
    year = int(year)
    if year < 1000 or year > 9999:
        print("Ошибка: год должен быть в диапозоне от 1000 до 9999 . " )
    else:
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            print(f"{year} год - високосный. " )
        else:
            print(f"{year} год - не високосный . " )
        