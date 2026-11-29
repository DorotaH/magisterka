l = list(map(int, input().split()))
k = int(input())
l.sort(reverse=True)
for _ in range(k):
    l[0] *= 2
print(sum(l))
