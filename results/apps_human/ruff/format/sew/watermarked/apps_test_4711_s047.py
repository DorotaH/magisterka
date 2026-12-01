a, b, c = map(int, input().split())

plan1, plan2 = a + b, b + c
plan3 = c + a

print(min(plan1, plan2, plan3))
