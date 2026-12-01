from  collections import  Counter
n = int(input())
A = sorted(map(int, input().split()))
m = A[-1]
C = Counter(A)
flags = [True for _ in range(m + 1)]
for  a in  A:
    if flags[a]:
        i = 2
        x = i * a
        while m >= x:
            flags[x] = False
            i = i + 1
            x = i * a
ans = 0
for  a in  set(A):
    if 1 == C[a] and flags[a]:
        ans += 1
print(ans)
