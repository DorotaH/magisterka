# A - +-x

# 標準入力 A B

A, B = list(map(int, input().split()))

if (B + A) <= (A - B):
    answer = B * A if (A - B) <= (B * A) else A - B
elif (B + A) <= (B * A):
    answer = B * A
else:
    answer = B + A

print(answer)
