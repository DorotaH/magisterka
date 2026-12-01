N = int(input())
l = [int(i) for i in input().split()]
m = []
for i in range(N):
    m.extend(abs(l[i] - l[j]) for j in range(i))
print(max(m))
