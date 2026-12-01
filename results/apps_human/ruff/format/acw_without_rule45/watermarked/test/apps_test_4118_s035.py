A, B = map(int, input().split())

total = B * A if 1 <= A <= 9 and 1 <= B <= 9 else -1
print(total)
