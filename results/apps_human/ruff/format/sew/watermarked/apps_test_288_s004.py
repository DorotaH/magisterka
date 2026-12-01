n = int(input())
prev = 1
cur = 2
iters = 0
while cur < n:
    prev, cur = cur, cur + prev
    iters += 1
ans = iters + bool(cur == n)
print(ans)
