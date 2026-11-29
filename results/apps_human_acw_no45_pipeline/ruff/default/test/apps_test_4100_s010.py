N, K, Q = map(int, input().split())

# TLEを防ぐため加点方式にする
attendee = N * [(K - Q)]
A = [0] * Q

for i in range(Q):
    A[i] = int(input())

for i in range(Q):
    attendee[A[i] - 1] += 1

# これだとTLE
"""
for i in range(Q):
    attendee = list(map(lambda x: x-1, attendee))
    attendee[A[i]-1]+=1 #添字に注意(1つずれる)
"""

for i in range(N):
    if 0 >= attendee[i]:
        print("No")
    else:
        print("Yes")
