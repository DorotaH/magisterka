n = int(input())

lucas = [2, 1]
lucas.extend(lucas[i - 2] + lucas[i - 1] for i in range(2, 1 + n))
print(lucas[-1])
