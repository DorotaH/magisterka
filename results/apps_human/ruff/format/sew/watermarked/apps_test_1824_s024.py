n = int(input())
a = sorted(map(int, input().split(" ")))
b = sorted(map(int, input().split(" ")))
c = sorted(map(int, input().split(" ")))

for i in range(0, len(a)):
    if i == n - 1 or b[i] != a[i]:
        print(a[i])
        break

for i in range(0, len(b)):
    if i == n - 2 or c[i] != b[i]:
        print(b[i])
        break
