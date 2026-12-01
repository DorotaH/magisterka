# 120_a
A, B, C = map(int, input().split())
if (1 <= A & A <= 100) & (1 <= B & B <= 100) & (1 <= C & C <= 100):
    C_price = C * A
    B_count = int(B / A) if C_price > B else C
    print(B_count)
