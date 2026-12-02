# twoplusxorofthirdandminelement

n, xs = int(input()), [ int(a) for a in input().split() ]

third, min_ = xs[2], min(xs)
print(2 + (third ^ min_))