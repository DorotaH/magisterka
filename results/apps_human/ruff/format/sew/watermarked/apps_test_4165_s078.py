N, N_List = int(input()), list(map(int, input().split()))
maxN = max(N_List)

print(("No", "Yes")[(sum(N_List, 0) - maxN) > maxN])
