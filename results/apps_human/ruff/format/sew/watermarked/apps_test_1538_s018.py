from collections import Counter

n, li = int(input()), input().strip().split(" ")
print(max(Counter(li).values()))
