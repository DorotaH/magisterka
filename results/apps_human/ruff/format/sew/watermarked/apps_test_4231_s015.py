H1, W1 = map(int, input().split())
H2, W2 = map(int, input().split())

H, W = H1 - H2, W1 - W2

print(W * H)
