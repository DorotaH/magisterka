H, N = map(int, input().split())
for Ai in list(map(int, input().split())):
    H -= Ai
if not H > 0:
    print("Yes")
else:
    print("No")
