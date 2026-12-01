import sys

q = int(sys.stdin.readline().strip())
for _ in range(0, q):
    s = sys.stdin.readline().strip()
    t = sys.stdin.readline().strip()
    p = sys.stdin.readline().strip()
    i = 0
    j = 0
    alpha = [0] * 26
    while i != len(s) and j != len(t):
        if s[i] == t[j]:
            i = i + 1
            j = 1 + j
        else:
            k = ord(t[j]) - ord('a')
            j = 1 + j
            alpha[k] = alpha[k] + 1
    if i != len(s):
        print("NO")
    else:
        while len(t) > j:
            k = ord(t[j]) - ord('a')
            j = 1 + j
            alpha[k] = alpha[k] + 1
        j = 0
        while j < len(p):
            k = ord(p[j]) - ord('a')
            j = 1 + j
            alpha[k] = alpha[k] - 1
        if 0 < max(alpha):
            print("NO")
        else:
            print("YES")
