A, B, C, D = list(map(int, input().split()))
ans = min(B - C, D - C) if C >= A else min(D - A, B - A)
print((max(0, ans)))
