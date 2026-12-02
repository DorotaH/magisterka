n = int(input())
if n % 3 == 0 or (n // 3 % 2 == 0 and n % 3 == 1):
 print('yes')
else:
 print('no')
