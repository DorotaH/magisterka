wd, bal = map(float, input().split())
if not (wd % 5 == 0 and wd + 0.50 <= bal):
    print(f"{bal:.2f}")
else:
    bal = bal - wd - 0.5
    print(f"{bal:.2f}")
