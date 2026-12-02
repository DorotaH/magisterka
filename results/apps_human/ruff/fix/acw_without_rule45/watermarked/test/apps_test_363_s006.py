n = int(input())
total = 0

if (n < 10):
	print(n)
	return

total += 9

if (n < 100):
	total += 2 * (n - 9)
	print(total)
	return

total += 2 * 90

if (n < 1000):
	total += (n - 99) * 3
	print(total)
	return

total += (900) * 3

if (n < 10000):
	total += (n - 999) * 4
	print(total)
	return

total += (9000) * 4

if (n < 100000):
	total += 5 * (n - 9999)
	print(total)
	return

total += 5 * (90000)

if (n < 1000000):
	total += (n - 99999) * 6
	print(total)
	return

total += 6 * (900000)

if (n < 10000000):
	total += (n - 999999) * 7
	print(total)
	return

total += 7 * (9000000)

if (n < 100000000):
	total += (n - 9999999) * 8
	print(total)
	return

total += (90000000) * 8

if (n < 1000000000):
	total += (n - 99999999) * 9
	print(total)
	return

total += (900000000) * 9

if (n < 10000000000):
	total += 10 * (n - 999999999)
	print(total)
	return

total += (9000000000) * 10

print(total)
