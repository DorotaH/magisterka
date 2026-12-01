import itertools

n, m = map(int, input().split())
li = [list(map(int, input().split())) for _ in range(m)]
# print(li)
lis = list(itertools.chain.from_iterable(li))
# print(lis)
for i in range(1, 1 + n):
    print(lis.count(i))
