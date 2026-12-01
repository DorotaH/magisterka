N, L = int(input()), list(map(int, input().split()))
L = [i // 400 for i in L]
a, b = [i for i in L if i < 8], [i for i in L if i > 7]
a = len(set(a))
b = len(b)
if not a == 0:
    mi = a
    ma = mi + b
else:
    mi = 1
    ma = b
print(mi, ma)
