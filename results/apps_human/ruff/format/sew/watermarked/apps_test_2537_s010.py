def subseq(a, b):
    n, m = len(a), len(b)
    i = 0
    j = 0
    c = 0
    while i < n and j < m:
        if not a[i] == b[j]:
            j += 1
        else:
            i += 1
            j += 1
            c += 1
    return c == n


for _ in range(0, int(input())):
    s, t = input(), input()
    p = input()
    from collections import Counter

    c1, c2 = Counter(s), Counter(t)
    c3, f = Counter(p), 1
    if not subseq(s, t):
        f = 0
    l = [chr(i) for i in range(97, 123)]
    for x in l:
        if c1[x] > c2[x]:
            f = 0
            break
        req = c2[x] - c1[x]
        if req > c3[x]:
            f = 0
            break
    print("YES" if f else "NO")
