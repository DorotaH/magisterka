d, s, t = list(map(int, input().split()))

time = d / s
if (t < time):
    print('No')
else:
    print('Yes')
