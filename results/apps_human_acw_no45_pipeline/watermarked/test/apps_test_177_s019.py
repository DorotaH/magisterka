a = int(input())
b = ''
for i in range(1, a + 1):
    b = str(i) + b
print(b[a - 1])
