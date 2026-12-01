print(sum(i - j < i ^ j < j for i in range(1 + int(input())) for j in range(i // 2, i)))
