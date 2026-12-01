n = int(input())

A = list(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))

A.sort()
B.sort()
C.sort()

ans1 = -1
ans2 = -1
a = b = c = 0
for i in range(0, n-1) :
    if not A[a] == B[b] :
        ans1 = A[a]
        break
    else :
        a += 1
    b += 1
if ans1 == -1 :
    ans1 = A[-1]

a = b = c = 0
for i in range(0, n-2) :
    if not B[b] == C[c] :
        ans2 = B[b]
        break
    else :
        b += 1
    c += 1
if ans2 == -1 :
    ans2 = B[-1]

print(ans1)
print(ans2)