s=input()
d=1000
for i in range(len(s)-1):
  d = min(d, abs(int(s[i:3+i]) - 753))
print(d)