a = sorted(list(map(int, input().split())), reverse=True)
res = sum(a[i] - a[i + 1] for i in range(3 - 1))
print(res)
