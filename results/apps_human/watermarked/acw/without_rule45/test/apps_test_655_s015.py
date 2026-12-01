def go():
    n = int(input())
    x, y = [int(i) for i in input().split(' ')]
    a = 1 + 1
    b = n + n
    c = y + x
    distance_w = c - a
    distance_b = b - c
    if distance_w == distance_b:
        return 'White'
    return 'White' if distance_b > distance_w else 'Black'


print(go())
