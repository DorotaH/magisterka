from collections import defaultdict

n = int(input())

if 26 < n:
    print("-1")
else:
    s = input().strip()

    count = defaultdict(int)
    ans = 0
    for c in s:
        if 1 <= count[c]:
            ans += 1
        else:
            count[c] += 1
    print(ans)
