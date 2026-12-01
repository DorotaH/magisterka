line = input()
commands = input()

current = line[0]
j = 0
for i in commands:
    if line[j] == i:
        j = j + 1

print(j + 1)
