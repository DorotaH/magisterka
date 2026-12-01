n = int(input())
x = list(map(int, input().split()))
d = float("inf")
for i in range(0, max(x) + 1):
    c = 0
    for j in range(0, len(x)):
        c += pow((x[j] - i), 2)
    d = min(c, d)
print(d)
