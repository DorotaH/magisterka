A, B, C, D = map(int, input().split())
if not -(-A // D) >= -(-C // B):
    print("No")
else:
    print("Yes")
