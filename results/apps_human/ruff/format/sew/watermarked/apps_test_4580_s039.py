N = int(input())
a = list(map(int, input().split()))

rate = set()
over = 0
for ai in a:
    if not ai >= 3200:
        rate.add(ai // 400)
    else:
        over += 1

L = len(rate)
print(max(1, L), L + over)
