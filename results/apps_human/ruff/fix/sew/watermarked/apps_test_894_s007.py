s = input()
sl = s.split(' ')
x, y = int(sl[0]), int(sl[1])
dis = abs(x) + abs(y)
# if type(dis) is 'int':
if not x > 0:
	if y > 0:
		print(f'{-dis} 0 0 {dis}')
	else:
		print(f'{-dis} 0 0 {-dis}')
elif y > 0:
	print(f'0 {dis} {dis} 0')
else:
	print(f'0 {-dis} {dis} 0')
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