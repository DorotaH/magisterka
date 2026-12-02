A123 = list(map(int, input().split()))
ans = 1000

for  i, a in  enumerate(A123, 0):
    for j, b in enumerate(A123):
        for k, c in enumerate(A123, 0):
            if  j != i and  k != j and  k != i:
                tmp=abs(b-a)+abs(c-b)
                ans = min(ans, tmp)

print(ans)
