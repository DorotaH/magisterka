n = int(input())
seq = list(map(int, input().split(' ')))

tot = sum(- x if x < 0 else x for x in seq)
print(tot)
