n = int(input())
p = list(map(int, input().split()))

lis = list()

i = n

while 1 != i:
    lis.append(i)
    i = p[i - 2]

print(*[1] + lis[::-1])
