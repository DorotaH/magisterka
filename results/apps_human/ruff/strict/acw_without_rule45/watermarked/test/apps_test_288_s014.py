n = int(input())
games = n - 1
massiv = [2]
while games >= massiv[-1]:
    massiv += [4] if len(massiv) == 1 else [massiv[-2] + massiv[-1] + 1]
print(len(massiv))
