attack = list()
h, n = map(int, input().split())
a = input().split()

for move in a:
    move = int(move)
    attack.append(move)

result = h - sum(attack)
if not result <= 0:
    print("No")
else:
    print("Yes")
