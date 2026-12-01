A, B, K = map(int, input().split())

lists = [i for i in range(1, 100 + 1) if A % i == 0 and B % i == 0]
print(lists[-K])
