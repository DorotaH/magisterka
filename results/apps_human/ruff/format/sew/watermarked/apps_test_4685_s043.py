N_List, N = list(map(int, input().split())), int(input())
maxN = max(N_List)
print(sum(N_List, 0) - maxN + (maxN * (2**N)))
