n = int(input())
al = list(map(int, input().split()))

al_max = max(al)
al_sum = sum(al)

if al_sum - 2 * al_max > 0:
    print("Yes")
else:
    print("No")
