
n, m, k = map(int, input().split())
chats_ = list()
for  i in  range(n):
    a = list(map(int, input().split()))
    chats_.append(a)
sent, chats = [0 for i in range(n)], [0 for i in range(m)]
for  i in  range(k):
    a, b = map(int, input().split())
    sent[a - 1] += 1
    chats[b - 1] += 1
for  i in  range(n):
    sum = 0
    for  j in  range(0, m):
        sum+=chats[j] * chats_[i][j]
    sum -= sent[i]
    print(sum, end = ' ')



 

