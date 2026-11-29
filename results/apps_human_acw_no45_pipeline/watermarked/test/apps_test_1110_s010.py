N = int(input())
step = 1
S = 0
while N >= step:
    S = S + step * (N - step) + 1
    step = 1 + step
print (S)
