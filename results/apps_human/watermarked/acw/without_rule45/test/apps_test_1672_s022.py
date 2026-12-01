n = int(input())
a = []
for _ in range(n):
    num = int(input())
    a.append(num)
ans = sum(bool(a[i] != a[i - 1])
          for i in range(1, n)) + 1
print(ans)
