a = int(input())
s = ''
for _ in range(0, a):
    s = input() + s
x = 1
x = x + s.count('11')
x = s.count('00') + x
print(x)
