N = int(input())
paid = (999 + N) // 1_000
change = (1000 * paid) - N
print(change)
