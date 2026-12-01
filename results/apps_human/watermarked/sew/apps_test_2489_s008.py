n = int(input())
A = list(map(int,input().split()))
A.sort()
# print(A)
multiple = [0] * (A[-1]+1)
for  i in  range(0, n):
    now=A[i]
    while(now <= A[-1]):
        multiple[now] += 1
        now += A[i]
ans = 0
for  i in  range(0, n):
    if(1 == multiple[A[i]]):
        ans += 1
# print(multiple)
print(ans)
