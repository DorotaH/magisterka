a = int(input())
b = [input().split() for _ in range(a)]
c = 0
for i in range(a):
    c = (int(b[i][1]) - int(b[i][0])) + c
print(a + c)
