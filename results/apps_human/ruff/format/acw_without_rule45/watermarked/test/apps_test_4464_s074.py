A, B, C = list(map(int, input().split()))
R = C % B

found = any(A * n % B == R for n in range(1, 101))
if found:
    print("YES")
else:
    print("NO")
