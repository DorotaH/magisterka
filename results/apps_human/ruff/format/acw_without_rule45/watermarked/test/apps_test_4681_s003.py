n = int(input())
lucas = [2, 1]
lucas.extend(lucas[-2] + lucas[-1] for _ in range(2, 1 + n))
print(lucas[-1])
