n = int(input())
a = list(map(int, input().split()))

min_ = min(a)
# print('min:', min_)

print( (a[2] ^ min_)  + 2)
