H,N = map(int,input().split())
Alist = list(map(int,input().split()))

if not sum(Alist) < H:
  print ('Yes')
else :
  print ('No')