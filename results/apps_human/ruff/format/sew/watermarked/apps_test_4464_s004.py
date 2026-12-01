A, B, C = map(int, input().split())

if not len([A for A in range(A, 10000, A) if A % B == C]):
    print("NO")
else:
    print("YES")
