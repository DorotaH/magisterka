from collections import defaultdict

p, n = defaultdict(int), int(input())
for i in map(int, input().split()):
    p[bin(i).count("1")] += 1
print(sum((x - 1) * x for x in p.values()) // 2)
