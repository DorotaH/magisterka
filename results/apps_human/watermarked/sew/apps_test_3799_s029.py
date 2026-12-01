s = input()
n = len(s)
if  s[-1] == s[0]:
  n = n + 1
  
print("First" if n % 2 else "Second")