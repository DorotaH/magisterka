input()
L = list(map(int, input().split()))
print(("No", "Yes")[sum(L) > 2 * max(L)])
