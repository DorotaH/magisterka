boys, girls = input().split()

boys = int(boys)
girls = int(girls)

print(boys + girls - 1)

for i in range(1, 1 + girls):
    print(1, i)

for i in range(2, 1 + boys):
    print(i, girls)
