"""
Задача 4: Создание матрицы
"""
matrix = [[0 for _ in range(5)] for _ in range(5)]

for i in range(5):
    matrix[i][i] = 1

for i in range(5):
    matrix[i][4-i] = 2

print("Матрица:")
for row in matrix:
    print(row)

all_elements = [x for row in matrix for x in row if x > 0]
print(f"Элементы > 0: {all_elements}")

transposed = [[matrix[j][i] for j in range(5)] for i in range(5)]
print("Транспонированная:")
for row in transposed:
    print(row)