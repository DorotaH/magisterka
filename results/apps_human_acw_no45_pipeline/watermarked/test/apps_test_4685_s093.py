l = list(map(int, input().split()))
k = int(input())
l.sort()
print(l[1] + l[0] + (2 ** k) * l[2])
