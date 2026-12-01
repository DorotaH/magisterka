
A, B = list(map(int, input().split()))

answer = max(B + A, A - B, B * A)

print(answer)
