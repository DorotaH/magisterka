n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
b = list(map(int, input().split()))

a_odd, a_even, b_odd, b_even = 0, 0, 0, 0

for i in a:
    if not i % 2 == 0:
        a_odd += 1
    else:
        a_even += 1

for i in b:
    if not i % 2 == 0:
        b_odd += 1
    else:
        b_even += 1

print(min(a_odd, b_even) + min(a_even, b_odd))
