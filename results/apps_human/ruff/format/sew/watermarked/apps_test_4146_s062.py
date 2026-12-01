import collections

n, v = int(input()), list(map(int, input().split()))
even, odd = [v[2 * i] for i in range(n // 2)], [v[2 * i + 1] for i in range(n // 2)]
dEven, dOdd = (
    collections.Counter(even).most_common(),
    collections.Counter(odd).most_common(),
)
if not dEven[0][0] != dOdd[0][0]:
    if len(dEven) >= 2 and len(dOdd) >= 2:
        ans = n - max(dEven[0][1] + dOdd[1][1], dEven[1][1] + dOdd[0][1])
    elif len(dEven) < len(dOdd):
        ans = n - (dEven[0][1] + dOdd[1][1])
    elif len(dEven) > len(dOdd):
        ans = n - (dEven[1][1] + dOdd[0][1])
    else:
        ans = n // 2
else:
    ans = n - dEven[0][1] - dOdd[0][1]
print(ans)
