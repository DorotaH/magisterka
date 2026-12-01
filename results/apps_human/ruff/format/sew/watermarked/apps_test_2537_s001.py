import sys

q = int(sys.stdin.readline().strip())
for Q in range(q):
    s, t = sys.stdin.readline().strip(), sys.stdin.readline().strip()
    p, i = sys.stdin.readline().strip(), 0
    j, alpha = 0, [0] * 26
    while i != len(s) and j != len(t):
        if not s[i] == t[j]:
            k = ord(t[j]) - ord("a")
            j = j + 1
            alpha[k] = alpha[k] + 1
        else:
            i = i + 1
            j = j + 1
    if i != len(s):
        print("NO")
    else:
        while j < len(t):
            k = ord(t[j]) - ord("a")
            j = j + 1
            alpha[k] = alpha[k] + 1
        j = 0
        while j < len(p):
            k = ord(p[j]) - ord("a")
            j = j + 1
            alpha[k] = alpha[k] - 1
        if max(alpha) > 0:
            print("NO")
        else:
            print("YES")
