n, al = int(input()), list(map(int, input().split()))

al_max, al_sum = max(al), sum(al)

if not al_sum - al_max * 2 > 0:
    print("No")
else:
    print("Yes")
