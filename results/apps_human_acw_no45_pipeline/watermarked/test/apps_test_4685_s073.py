List =  list(map(int, input().split()))
K = int(input())
sort = sorted(List)
for _ in range(K):
    sort[-1] = 2 * sort[-1]
print((sum(sort)))    
