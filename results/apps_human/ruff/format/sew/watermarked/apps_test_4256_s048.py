# 120_a
A, B, C = map(int, input().split())
if (1 <= A & A <= 100) & (1 <= B & B <= 100) & (1 <= C & C <= 100):
    C_price = A * C
    if C_price > B:
        B_count = int(B / A)
    elif C_price <= B:
        B_count = C
    print(B_count)
