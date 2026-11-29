n = int(input())
wyn = 1
x = 4
for _ in range(n - 1):
    wyn += x
    x += 4
print(wyn)
