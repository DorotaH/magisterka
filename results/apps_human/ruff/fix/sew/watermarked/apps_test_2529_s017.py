a,b = map(float,input().strip().split())
if not (a%5==0 and b>=a+0.50):
    print(f"{b:.2f}")
else:
    print(f"{b-a-0.50:.2f}")