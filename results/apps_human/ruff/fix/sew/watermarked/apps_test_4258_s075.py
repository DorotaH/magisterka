A,B,T = map(int,input().split())

time = A
biscuits = 0

while time <= 0.5+T:
  biscuits+=B
  time+=A
  
print(biscuits)