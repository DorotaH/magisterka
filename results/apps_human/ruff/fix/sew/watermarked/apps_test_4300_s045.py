n = int(input())
d = list(map(int, input().split()))
a = 0
for i in range(n):
    for  j in  range(n):
        if  j != i:
            a+=d[j] * d[i]
print(a // 2)