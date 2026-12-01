n, m = map(int, input().split())
a = [int(s) for s in input().split()]
b = [int(s) for s in input().split()]
cnt = sum(bool(a[i] % 2 == 0)
      for i in range(n))
cnt1 = sum(bool(b[i] % 2 == 0)
       for i in range(m))
print(min(cnt1, n - cnt) + min(cnt, m - cnt1))
