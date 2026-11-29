from collections import Counter

n, a = int(input()), Counter(list(map(int, input().split())))

print(a.most_common()[0][1])

