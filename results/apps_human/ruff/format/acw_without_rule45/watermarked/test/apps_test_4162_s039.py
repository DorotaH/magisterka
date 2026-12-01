N = int(input())
N_List = list(map(int, input().split()))
ans = sum(N_List[i] - 1 for i in range(N))
print(ans)
