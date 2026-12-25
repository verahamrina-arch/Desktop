print("Задани 1 очистка и регистр")
s = " Привет, Python! "
s = s.strip() # удаляет пробелы
print(s)
print(s.upper()) # в верхний регистр
print(s.lower()) # в нижний  регистр

print("\n Индексы и срезы")
s = "программа"
print(s[0]) # первый
print(s[-1]) # послед
print(s[:3]) # три
print(s[::-1]) # обрат

print("\n Разбиение и сборка")
s = "Иванов Иван Иванович"
parts = s.split() # разбиваем на отдел слова
for part in parts: 
    print(part)

print(" | ".join(parts)) # объединяем через раздел

print("\n каталог товаров")
products = {"яблоко": 80, "груша": 120}
products["слива"] = 150
products["яблоко"] = 90
del products["груша"]
print(products)
print(len(products))

print("\n Профтль студента")
student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан")) # значение по умолч
print("group" in student)

print("\n Успешный результат")
results = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in results.items(): # items- похволяет получить ключ и значение одновременно
    if score >= 60:
        print(name, "-", score)

print("\n Частота слов")
s = "москва казань москва"
words = s.split()
frequency = {} # создаем пустой слов
for word in words: 
    frequency[word] = frequency.get(word, 0) + 1 # проверяем сколько раз слово уже встр

for word, count in frequency.items(): # впроверяем слово и колво повтор
    print(word, count) # вывод колво повтор