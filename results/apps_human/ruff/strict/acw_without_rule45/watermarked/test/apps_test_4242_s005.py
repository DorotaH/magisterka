A, B, K = map(int, input().split())
lst = [n for n in range(1, 1 + min(A, B)) if B % n == 0]
lst2 = [m for m in lst if A % m == 0]
print(sorted(lst2, reverse=True)[K - 1])
