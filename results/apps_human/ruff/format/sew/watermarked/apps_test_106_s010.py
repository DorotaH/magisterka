n, m, k = list(map(int, input().split()))
a, b = list(map(int, input().split()))
podE = a // (m * k)
if a % (m * k) != 0:
    podE = podE + 1
podN = b // (m * k)
if b % (m * k) != 0:
    podN = podN + 1
etE = (a % (m * k)) // k
if (a % (m * k)) % k != 0:
    etE = etE + 1
etN = (b % (m * k)) // k
if (b % (m * k)) % k != 0:
    etN = etN + 1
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
elif podN == podE:
    print(min(5 * abs(etE - etN), 10 + abs(etE - etN)))
else:
    down, move = (
        min((etE - 1) * 5, 10 + (etE - 1)),
        min(abs(podE - podN), (n - max(podN, podE)) + min(podE, podN)) * 15,
    )
    up = min(5 * (etN - 1), 10 + (etN - 1))
    print(down + move + up)
