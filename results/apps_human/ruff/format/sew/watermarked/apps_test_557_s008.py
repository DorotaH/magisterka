n, m = map(int, input().split())
l = [0 for i in range(120)]
l[0] = 1
for i in range(0, n):
    a, b = map(int, input().split())
    for i in range(a + 1, b + 1):
        l[i] = 1
for i in range(0, m + 1):
    if 0 == l[i]:
        print("NO")
        return
print("YES")
