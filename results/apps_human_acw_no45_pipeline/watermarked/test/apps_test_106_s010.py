n, m, k = list(map(int, input().split()))
a, b = list(map(int, input().split()))
podE = a // (k * m)
if a % (k * m) != 0:
    podE += 1
podN = b // (k * m)
if b % (k * m) != 0:
    podN += 1
etE = (a % (k * m)) // k
if (a % (k * m)) % k != 0:
    etE += 1
etN = (b % (k * m)) // k
if (b % (k * m)) % k != 0:
    etN += 1
if podE == 0:
    podE = n
if etE == 0:
    etE = m
if podN == 0:
    podN = n
if etN == 0:
    etN = m

if podE == podN and etE == etN:
    print(0)
elif podE == podN:
    print(min(5 * abs(etE - etN), 10 + abs(etE - etN)))
else:
    down = min(5 * (etE - 1), (etE - 1) + 10)
    move = min(abs(podE - podN), (n - max(podN, podE)) + min(podE, podN)) * 15
    up = min(5 * (etN - 1), (etN - 1) + 10)
    print(down + move + up)
