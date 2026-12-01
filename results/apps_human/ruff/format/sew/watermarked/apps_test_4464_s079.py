A, B, C = map(int, input().split())
while 0 != B:
    A, B = B, A % B
print("YES" if C % A == 0 else "NO")
