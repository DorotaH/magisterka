input()
x = list(map(int, input().split()))
r = 10**10
for i in range(min(x), 1 + max(x)):
    s = sum((i - j) ** 2 for j in x)
    r = min(r, s)
print(r)
