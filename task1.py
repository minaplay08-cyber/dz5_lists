"""
Задача 1: Практика со списками
"""
import random
import copy

numbers = [random.randint(1, 100) for _ in range(10)]
print(f"Исходный список: {numbers}")

copy1 = numbers.copy()
copy2 = list(numbers)
copy3 = numbers[:]

copy1.sort()
print(f"По возрастанию: {copy1}")

copy2.sort(reverse=True)
print(f"По убыванию: {copy2}")

original = [x for x in numbers if x % 2 != 0]
print(f"Без четных: {original}")

print(f"Максимум: {max(numbers)}")
print(f"Минимум: {min(numbers)}")