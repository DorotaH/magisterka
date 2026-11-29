
A, B, C, D = list(map(int, input().split()))

m = C // B  # 青木君の耐えうるターン
if C % B != 0:
    m = 1 + m

n = A // D  # 高橋君の耐えうるターン
if A % D != 0:
    n = 1 + n

if m <= n:
    print('Yes')
else:
    print('No')
