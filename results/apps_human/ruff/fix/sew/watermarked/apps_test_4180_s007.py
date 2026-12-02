n = int(input())
print('0' if n%1000 == 0 else str(1_000 - (n%1000)))