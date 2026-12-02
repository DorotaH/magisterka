a = input()
b, c=len(a), 0
d = 0
if b%2 == 0:
  for  i in  range(b//2):
    if a[2*i] == "1":
      c+=1
    if a[1+2*i] == "0":
      c+=1
  for  i in  range(b//2):
    if a[2*i] == "0":
      d+=1
    if a[1+2*i] == "1":
      d+=1
  if not c>d:
    print(c)
  else:
    print(d)
if b%2 == 1:
  for  i in  range(b//2):
    if a[2*i] == "1":
      c+=1
    if a[1+2*i] == "0":
      c+=1
  if  a[-1] == "1":
    c+=1
  for  i in  range(b//2):
    if a[2*i] == "0":
      d+=1
    if a[1+2*i] == "1":
      d+=1
  if  a[-1] == "0":
    d+=1
  if not c>d:
    print(c)
  else:
    print(d)