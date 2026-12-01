# import sys
# sys.stdin = open('in.txt', 'r')

input()
a = list(map(int, input().split()))
b = list(map(int, input().split()))

candi = list()
for x in a:
    mx = x * b[0]
    for y in b:
        mx = max(mx, y * x)

    candi.append(mx)

candi.sort()
print(candi[-2])
