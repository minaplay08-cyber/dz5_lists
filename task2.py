"""
Задача 2: Генераторы списков
"""
squares = [x**2 for x in range(1, 21)]
print(f"Квадраты 1-20: {squares}")

divisible = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(f"Делятся на 3 и 5: {divisible}")

text = "Python is awesome!"
chars = [c.upper() for c in text]
print(f"Символы верх регистра: {chars}")

celsius = [0, 20, 100, -10, 25]
fahrenheit = [c * 9/5 + 32 for c in celsius]
print(f"По Фаренгейту: {fahrenheit}")

words = ["apple", "banana", "cherry", "date"]
lengths = [len(w) for w in words if len(w) > 4]
print(f"Длины слов > 4: {lengths}")