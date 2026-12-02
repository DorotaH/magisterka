# cook your dish here
n,q = list(map(int,(input()).split()))
a = list(map(int,(input()).split()))
l = [j for j in range(1,max(a)+1) if min(a)<=j<=max(a)]
for i in range(q):
 t = int(input())
 if t not in l:
  print("No")
 else:
  print("Yes")