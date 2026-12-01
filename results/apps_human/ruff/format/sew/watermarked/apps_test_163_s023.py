n, k = list(map(int, input().split()))
s = input()
a = s.index("G")
b = s.index("T")
d = [0] * 1000
d[a] = 1
for j in range(0, 200):
    for i in range(0, n):
        if i - k >= 0 and 1 == d[i - k] and s[i] != "#":
            d[i] = 1
        if 1 == d[i + k] and s[i] != "#":
            d[i] = 1
if d[b]:
    print("YES")
else:
    print("NO")
