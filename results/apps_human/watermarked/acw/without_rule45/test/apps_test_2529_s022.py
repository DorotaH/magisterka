wd, bal = map(float, input().split())
if (wd % 5 == 0 and 0.50 + wd <= bal):
    bal = bal - wd - 0.5
print(f'{bal:.2f}')
