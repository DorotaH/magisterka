N, M = list(map(int, input().split()))
K1 = [list(map(int, input().split())) for i in range(N)]
    
new_K1 = list()
for n in range(0, N):
    del  K1[n][0] 
    new_K1.extend(K1[n])

count = 0
for y in range(1, 1 + M):
    if  new_K1.count(y)==N:
        count += 1

print(count)