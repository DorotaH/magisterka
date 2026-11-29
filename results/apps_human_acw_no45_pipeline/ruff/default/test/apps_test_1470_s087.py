N = int(input())

X = 2 * (N // 11)

if 6 < (N % 11):
    X += 2
elif 0 < (N % 11):
    X += 1

print(X)
