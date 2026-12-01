n, a = int(input()), list(map(int, input().split()))
b, c = [i for i in a if i > 0], [i for i in a if i <= 0]
sb = sc = 0
if len(b) != 0:
    sb = sum(b)
if len(c) != 0:
    sc = sum(c)
print(sb - sc)
