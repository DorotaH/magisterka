a, b, c = list(map(int, input().split()))
into_a = a - b
remain_c = c - into_a

if 0 < remain_c:
    print(remain_c)
else:
    print((0))
