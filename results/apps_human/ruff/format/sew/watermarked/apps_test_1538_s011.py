from collections import Counter

n, a = int(input()), list(map(int, input().split()))

print(max(list(Counter(a).values())))
