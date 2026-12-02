n = int(input())
list_p = sorted([int(input()) for n in range(n)])
print(sum(list_p[:n - 1], 0) + (list_p[n - 1] // 2))