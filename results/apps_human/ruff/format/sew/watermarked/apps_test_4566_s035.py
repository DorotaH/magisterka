# n = int(input())
n, m = list(map(int, input().split()))
# l = list(map(int,input().split()))
# l = [list(map(int,input().split())) for i in range(n)]
dic = {i: 0 for i in range(1, n + 1)}
for i in range(0, m):
    a, b = list(map(int, input().split()))
    dic[a] = 1 + dic[a]
    dic[b] = 1 + dic[b]

for i in range(1, 1 + n):
    print((dic[i]))
