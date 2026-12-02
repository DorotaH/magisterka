A, B=int(input()), int(input())
N = A + B + 1
print(*[1+x if x < A else N + A - x for x in range(N)])