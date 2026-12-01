A, B = int(input()), int(input())
N = A + B + 1
print(*[1 + x if A > x else N + A - x for x in range(0, N)])
