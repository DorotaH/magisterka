n = int(input())
c = [0] * 200
for i in range(0, n):
    a = list(map(int, input().split()))
    for i in range(1, len(a)):
        c[a[i]] += 1
for i in range(0, len(c)):
    if n == c[i]:
        print(i, end=" ")
