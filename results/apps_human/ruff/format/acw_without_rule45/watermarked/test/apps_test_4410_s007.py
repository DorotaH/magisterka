import math

for _ in range(int(input())):
    n, k = map(int, input().split())
    s = input()
    ind = [i for i in range(n) if s[i] == "1"]
    if not ind:
        print(math.ceil(n / (k + 1)))
        continue
    count = ind[0] // (k + 1)
    for i in range(1, len(ind)):
        count += max(0, math.ceil((ind[i] - ind[i - 1] - 2 * k - 1) / (k + 1)))
    count += (n - ind[-1] - 1) // (k + 1)
    print(count)
