# A - Favorite Sound

A, B, C = list(map(int, input().split()))

# A enn B kai MAX c

answer = C if C * A <= B else B // A
print(answer)
