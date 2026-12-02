n = int(input())
a = [int(input()) for _ in range(n)]
count = sum(bool(a[i] != a[i - 1])
            for i in range(1, n)) + 1
print(count)
