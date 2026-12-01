a, b, c = list(map(int, input().split()))
into_a = a - b
remain_c = c - into_a

if not remain_c > 0:
    print((0))
else:
    print(remain_c)
