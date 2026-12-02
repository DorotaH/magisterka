s = input()
sl = s.split(' ')
x = int(sl[0])
y = int(sl[1])
dis = abs(y) + abs(x)
# if type(dis) is 'int':
if x > 0:
	if y > 0:
		print(f'0 {dis} {dis} 0')
	else:
		print(f'0 {-dis} {dis} 0')
elif y > 0:
	print(f'{-dis} 0 0 {dis}')
else:
	print(f'{-dis} 0 0 {-dis}')
# else:
# 	if x > 0:
# 		if y > 0:
# 			print('0 {} {} 0'.format(floor(dis)+1, floor(dis)+1))
# 		else:
# 			print('0 {} {} 0'.format(floor(dis)+1, -(floor(dis)+1)))
# 	else:
# 		if y > 0:
# 			print('0 {} {} 0'.format(-(floor(dis)+1), floor(dis)+1))
# 		else:
# 			print('0 {} {} 0'.format(-(floor(dis)+1), -(floor(dis)+1)))
