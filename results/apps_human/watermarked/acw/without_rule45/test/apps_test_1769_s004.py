a = int(input())
b = int(input())
tot = a + b + 1
x = 1 + b
s = ''
for i in range(x, 1 + tot):
    s += str(i)
    s += ' '

for I in range(b, 0, -1):
    s += str(I)
    s += ' '
print(s)
