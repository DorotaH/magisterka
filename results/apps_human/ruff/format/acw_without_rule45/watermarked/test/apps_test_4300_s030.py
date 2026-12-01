n = int(input())
d = list(map(int, input().split()))
ml = []
for i in range(n):
    ml.extend(d[i] * d[j] for j in range(i + 1, n))
print(sum(ml))
