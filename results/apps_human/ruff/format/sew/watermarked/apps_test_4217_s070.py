n, m = list(map(int, input().split()))
like = [0] * m
for _ in range(0, n):
    al = list(map(int, input().split()))
    k, ai = al[0], al[1:]
    for a in ai:
        like[a - 1] += 1

print((like.count(n)))
