n, m = map(int, input().split(" "))
if 1 == n:
    print(1)
    return
r, l = n - m, m
print(m - 1 if r < l else m + 1)
