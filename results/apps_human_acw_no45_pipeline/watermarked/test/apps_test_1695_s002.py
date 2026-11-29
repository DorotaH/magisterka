from sys import stdin, stdout, exit

n, m = list(map(int, stdin.readline().split()))
cts = [5 * [0] for _ in range(m)]
for _ in range(n):
    s = stdin.readline().strip()
    for j, c in enumerate(s):
        cts[j][ord(c) - ord('A')] += 1

a = list(map(int, stdin.readline().split()))
ans = sum(a[j] * max(cts[j]) for j in range(m))
stdout.write("\n" + str(ans))
