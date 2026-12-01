A, B, C, D = map(int, input().split())
m, n = A // D, C // B
if A % D != 0:
    m = m + 1
if C % B != 0:
    n = n + 1
if not m >= n:
    print("No")
else:
    print("Yes")
