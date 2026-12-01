# import sys
# sys.stdin = open('in.txt', 'r')

input()
a = list(map(int, input().split()))
b = list(map(int, input().split()))

candi = []
for x in a:
    mx = b[0] * x
    for y in b:
        mx = max(mx, y * x)

    candi.append(mx)

candi.sort()
print(candi[-2])
