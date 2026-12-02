s='heidi'
c=0
for i in input():
  if  s[c]==i:c=c+1
  if  c == 5:break
print('YES' if  c==5 else 'NO')