"""
Задача 3: Обработка данных студентов
"""
students = [
    {"name": "Анна", "age": 20, "grades": [4, 5, 4, 3]},
    {"name": "Борис", "age": 19, "grades": [3, 4, 3, 5]},
    {"name": "Виктор", "age": 21, "grades": [5, 5, 5, 5]},
    {"name": "Галина", "age": 20, "grades": [4, 4, 3, 4]},
    {"name": "Дмитрий", "age": 22, "grades": [3, 3, 4, 3]}
]

names = [s["name"] for s in students]
print(f"Имена: {names}")

older_20 = [s for s in students if s["age"] > 20]
print(f"Старше 20: {[s['name'] for s in older_20]}")

avg_grades = {s["name"]: sum(s["grades"])/len(s["grades"]) for s in students}
print(f"Средние баллы: {avg_grades}")

top_students = [s for s in students if sum(s["grades"])/len(s["grades"]) > 4.0]
print(f"Выше 4.0: {[s['name'] for s in top_students]}")

info = [f"{s['name']} ({s['age']}): {sum(s['grades'])/len(s['grades']):.2f}" for s in students]
print(f"Информация: {info}")