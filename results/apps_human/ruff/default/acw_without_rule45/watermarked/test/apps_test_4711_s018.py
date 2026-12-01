(
    a,
    b,
    c,
) = list(map(int, input().split()))

ring = [a, b, c]
ring.sort()
print((ring[0] + ring[1]))
