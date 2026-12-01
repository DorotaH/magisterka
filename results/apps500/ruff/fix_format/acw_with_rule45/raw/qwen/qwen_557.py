A, B, C = map(int, input().split())

# Check if C is already congruent to 0 modulo B
if C == 0 or A % B == C:
    print("YES")
else:
    print("NO")
