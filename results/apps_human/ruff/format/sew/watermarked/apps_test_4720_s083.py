a = int(input())
x = ""
y = 0
for i in range(a):
    x = input().split()
    y += 1 + abs(int(x[0]) - int(x[1]))
print(y)
