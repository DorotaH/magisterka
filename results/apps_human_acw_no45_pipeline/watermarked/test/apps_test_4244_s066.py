N = int(input())
X = list(map(int, input().split()))
_min = min(X)
_max = max(X)
_sum = 1000000000
for i in range(_min, 1 + _max):
    temp = sum((x - i) * (x - i) for x in X)
    if temp < _sum:
        _sum = temp
print(_sum)
