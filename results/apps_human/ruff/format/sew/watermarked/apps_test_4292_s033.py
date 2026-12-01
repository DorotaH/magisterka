N, P = list(map(int, input().split())), list(map(int, input().split()))
print(sum(sorted(P)[: N[1]], 0))
