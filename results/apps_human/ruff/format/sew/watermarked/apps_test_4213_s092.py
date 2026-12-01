N = int(input())
l = [int(i) for i in input().split()]
m = list()
for i in range(0, N):
    for j in range(0, i):
        m.append(abs(l[i] - l[j]))
print(max(m))
