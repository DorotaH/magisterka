N = int(input())
N_List = list(map(int, input().split()))
maxN = max(N_List)

print(("No", "Yes")[maxN < (sum(N_List) - maxN)])
