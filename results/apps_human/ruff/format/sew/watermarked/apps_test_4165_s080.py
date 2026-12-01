input()
L = list(map(int, input().split()))
print(("No", "Yes")[sum(L, 0) > 2 * max(L)])
