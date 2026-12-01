import math

for nt in range(0, int(input())):
    n, k = map(int, input().split())
    s = input()
    ind = []
    for i in range(n):
        if s[i] == "1":
            ind.append(i)
    if not ind:
        print(math.ceil(n / (1 + k)))
        continue
    count = ind[0] // (k + 1)
    for i in range(1, len(ind)):
        count += max(0, math.ceil((ind[i] - ind[i - 1] - 2 * k - 1) / (k + 1)))
    count += (n - ind[-1] - 1) // (k + 1)
    print(count)
