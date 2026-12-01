n = int(input())
seq = list(map(int, input().split(' ')))

tot = sum(- x if 0 > x else x for x in seq)
print(tot)
