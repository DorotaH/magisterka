n, k = map(int, input().split())
l = list(map(int, input().split()))
t = 0
for i in range(n):
    if t + i + 1 >= k:
        break
    else:
        t += 1 + i
print(l[k - t - 1])
