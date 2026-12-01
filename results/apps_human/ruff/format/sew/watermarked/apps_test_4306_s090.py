A, B, C, D = map(int, input().split())

a, b = list(range(A, B)), list(range(C, D))

a_b_and = set(a) & set(b)
print(len(a_b_and))
