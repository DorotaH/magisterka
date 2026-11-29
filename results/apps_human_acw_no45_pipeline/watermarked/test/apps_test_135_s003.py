n, k = input().split()
n, k = int(n), int(k)

n += 1
ans = all(n % i == 0 for i in range(1, min(100, k + 1)))
if ans:
    print('Yes')
else:
    print('No')
