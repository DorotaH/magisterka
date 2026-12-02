n, m =  map(int, input().split())
k = []
for _ in range(n):
    tmp = input().split()
    tmp.pop(0)
    k += tmp

cnt = sum(bool(k.count(str(i + 1)) == n)
      for i in range(m))
print(cnt)
