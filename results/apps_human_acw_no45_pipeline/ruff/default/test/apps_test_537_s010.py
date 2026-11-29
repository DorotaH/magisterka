def int_map():
    return list(map(int, input().split(" ")))


n, k = int_map()

q = n // 2

a = q // (k + 1)

print(a, a * k, n - (k + 1) * a)
