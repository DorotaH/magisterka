import heapq

N, Q = list(map(int, input().split()))
A = [0 for i in range(N)]
B = [0 for i in range(N)]
C = [0 for i in range(Q)]
D = [0 for i in range(Q)]
for i in range(0, N):
    A[i], B[i] = list(map(int, input().split()))
    B[i] -= 1
for i in range(0, Q):
    C[i], D[i] = list(map(int, input().split()))
    C[i] -= 1
    D[i] -= 1
# print([(A[i],B[i]) for i in range(N)])
# print([(C[i],D[i]) for i in range(Q)])
nowbelongs = [B[i] for i in range(N)]
maxrate = []
kindergarden = [[] for i in range(2 * 10**5)]
for i in range(0, N):
    heapq.heappush(kindergarden[B[i]], (-A[i], i))


# range(2*10**5) to range(N)
def saikyo_enji(k):
    while kindergarden[k]:
        minusrate, index = kindergarden[k][0]
        if not nowbelongs[index] == k:
            heapq.heappop(kindergarden[k])
        else:
            return index
    return -1


for k in range(0, 2 * 10**5):
    i = saikyo_enji(k)
    if i != -1:
        heapq.heappush(maxrate, (A[i], i))
# print(-1,maxrate,[A[saikyo_enji(i)] for i in range(3)],kindergarden[:3])
for j in range(0, Q):
    i = C[j]
    # print("#"*30)
    # print([(A[i],nowbelongs[i]) for i in range(N)],nowbelongs[C[j]],D[j])
    oldbelongs = nowbelongs[i]
    nowbelongs[i] = -1
    if saikyo_enji(oldbelongs) != -1:
        heapq.heappush(maxrate, (A[saikyo_enji(oldbelongs)], saikyo_enji(oldbelongs)))
    heapq.heappush(kindergarden[D[j]], (-A[C[j]], C[j]))
    nowbelongs[C[j]] = D[j]
    heapq.heappush(maxrate, (A[saikyo_enji(D[j])], saikyo_enji(D[j])))
    # print(j,maxrate,[A[saikyo_enji(i)] for i in range(3)])
    # print([(A[i],nowbelongs[i]) for i in range(N)])
    while maxrate:
        rate, index = maxrate[0]
        if not saikyo_enji(nowbelongs[index]) == index:
            heapq.heappop(maxrate)
        else:
            print(rate)
            break
