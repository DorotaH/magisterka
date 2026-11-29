N = list(map(int, input().strip().split()))
state = -1
if (1 <= N[0] and 9 >= N[0] and N[1] >= 1 and N[1] <= 9):
  state = N[1] * N[0]
print(state)
