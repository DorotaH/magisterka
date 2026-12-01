from collections import Counter

n, a = int(input()), list(map(int, input().split()))
c = Counter(a)
print(c.most_common(1)[0][1])
