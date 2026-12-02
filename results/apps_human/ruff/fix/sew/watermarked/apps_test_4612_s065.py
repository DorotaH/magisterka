a,b = map(int,input().split())

if not (a+b)%2==0:
  print(f"{(a+b)/2-0.5+1:.0f}")
else:
  print(f"{(a+b)/2:.0f}")