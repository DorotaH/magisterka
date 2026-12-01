H, N = map(int, input().split())
for Ai in list(map(int, input().split())):
    H -= Ai
if 0 < H:
    print("No")
else:
    print("Yes")
