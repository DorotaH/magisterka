n = int(input())
parent = [*map(int, input().split())]
l = [n]
while 1 != l[-1]:
    l.append(parent[l[-1] - 2])
print(" ".join(map(str, l[::-1])))
