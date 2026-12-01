lst = input().split()

N, K = int(lst[0]), int(lst[1])

print(K * ((K - 1) ** (N - 1)))
