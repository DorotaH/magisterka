n = int(input())
l1 = sorted(list(map(int,input().split())))
l2 = sorted(list(map(int,input().split())))+[-1]
l3 = sorted(list(map(int,input().split())))+[-1,-1]

for i in range(n):
    if  l2[i] != l1[i]:
        w=l1[i]
        break

for i in range(n):
    if  l3[i] != l2[i]:
        x=l2[i]
        break

print(w)
print(x)