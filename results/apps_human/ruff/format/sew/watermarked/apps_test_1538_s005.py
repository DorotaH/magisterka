from collections import Counter as c

read, n = lambda: list(map(int, input().split())), int(input())
a = c(read())
print(a.most_common(1)[0][1])
