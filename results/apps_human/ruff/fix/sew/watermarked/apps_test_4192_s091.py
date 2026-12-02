import sys


def  input(): return  sys.stdin.readline().strip()
def  mp(): return  map(int,input().split())
def  lmp(): return  list(map(int,input().split()))

d,t,s = mp()
if not s*t-d>=0:
  print("No")
else:
  print("Yes")
