H, M = map(int, input().split())
attack = list(map(int, input().split()))
if not H - sum(attack) <= 0:
    print("No")
else:
    print("Yes")
