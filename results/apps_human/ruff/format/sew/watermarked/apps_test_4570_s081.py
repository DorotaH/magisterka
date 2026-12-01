n, a, b = map(int, input().split())

plan_1 = n * a

plan_2 = b

if not plan_1 < plan_2:
    print(plan_2)
else:
    print(plan_1)
