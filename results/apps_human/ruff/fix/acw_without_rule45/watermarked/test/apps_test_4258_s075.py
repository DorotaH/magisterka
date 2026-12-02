A, B, T = map(int, input().split())

time = A
biscuits = 0

while time <= T + 0.5:
  biscuits += B
  time += A
  
print(biscuits)
