input()
a = list(map(int, input().split()))
print(sum(x for x in a if 0 < x) - sum(x for x in a if 0 > x))
