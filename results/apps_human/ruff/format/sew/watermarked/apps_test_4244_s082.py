input()
x = list(map(int, input().split()))
r = 10**10
for i in range(min(x), 1 + max(x)):
    s = 0
    for j in x:
        s += pow((i - j), 2)
    r = min(r, s)
print(r)
