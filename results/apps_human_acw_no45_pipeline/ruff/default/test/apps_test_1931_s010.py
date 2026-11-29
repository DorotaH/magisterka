T = int(input())

for _ in range(T):
    n = int(input())
    count = 0
    while 2 <= n:
        h = (-1 + (1 + 24 * n) ** 0.5) // 6
        stack_cards = ((h**2) * 3 + h) // 2
        count += 1
        n = n - stack_cards

    print(count)
