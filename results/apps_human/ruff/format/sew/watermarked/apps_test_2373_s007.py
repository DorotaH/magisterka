N = int(input())
p = list(map(int, input().split()))

count = flag = 0
for i in range(N):
    if flag:
        flag = 0
        continue
    if p[i] == 1 + i:
        count = count + 1
        if i < N - 1 and p[1 + i] == 2 + i:
            flag = 1

print(count)
