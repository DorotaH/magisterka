# A - +-x

# 標準入力 A B

A, B = list(map(int, input().split()))

if (A + B) <= (A - B):
    answer = A * B if (A - B) <= (A * B) else A - B
elif (A + B) <= (B * A):
    answer = B * A
else:
    answer = A + B

print(answer)
