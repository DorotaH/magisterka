n, k = list(map(int, input().split()))
l = [0] + list(map(int, input().split()))
m = 0
for i in range(1, 1 + n):
    if i * (i + 1) < k + k:
        m = i
    else:
        break
print(l[k - (m * (1 + m) >> 1)])
        
