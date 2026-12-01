N, M = map(int, input().split())
attack = list(map(int, input().split()))
if not sum(attack) >= N:
    print("No")
else:
    print("Yes")
