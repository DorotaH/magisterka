a, b, c = map(int, input().split())

can_listen = b // a

if not can_listen < c:
    print(c)
else:
    print(can_listen)
