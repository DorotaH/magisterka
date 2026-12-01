def mountain(a, b):
    z = list()
    z.extend(i for i in range(1, a + 1))
    z.extend(i for i in range(a + b + 1, a, -1))
    return z


A = int(input())
B = int(input())
print(*mountain(A, B))
