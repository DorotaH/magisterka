# sorry for the source code iam a newbie in Python
import collections

n = int(input())
s = [list(map(int, input().split())) for _ in range(3)]
print(list(collections.Counter(s[0]) - collections.Counter(s[1]))[0])
print(list(collections.Counter(s[1]) - collections.Counter(s[2]))[0])

