T = int(input())

for tc in range(0, T):
    n, count = int(input()), 0
    while n >= 2:
        h = (-1 + (1 + 24 * n) ** 0.5) // 6
        stack_cards = (3 * (h**2) + h) // 2
        count = count + 1
        n = n - stack_cards

    print(count)
