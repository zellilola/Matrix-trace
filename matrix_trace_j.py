import random

n = int(input("Введите количество строк матрицы: "))

matrix = []
trace = 0

for i in range(n):
    row = []
    for j in range(n):
        value = random.randint(1, 100)
        row.append(value)
        if i == j:        
            trace += value
    matrix.append(row)

print("\nВаша матрица:")

for row in matrix:
    for value in row:
        print(f"{value:3}", end=" ")
    print()

print("\nСлед матрицы:", trace)