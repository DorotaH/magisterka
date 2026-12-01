S, W = map(int, input().split())
if S < W:
    print("unsafe")
elif W == S:
    print("unsafe")
else:
    print("safe")
