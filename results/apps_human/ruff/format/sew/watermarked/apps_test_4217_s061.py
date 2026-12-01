n, m = map(int, input().split())
k = []
cnt = 0

for i in range(0, n):
    tmp = input().split()
    tmp.pop(0)
    k += tmp

for i in range(0, m):
    if k.count(str(1 + i)) == n:
        cnt += 1

print(cnt)
