n = int(input())
d = list(map(int, input().split()))

s = 0

for i in range(0, n):
    for  j in  range(0, n):
        if  j > i:
            s+=(d[j] * d[i])

print(s)