a, b, c = list(map(int, input().split()))
can_listen = b // a
if not can_listen >= c:
    print(can_listen)
else:
    print(c)
