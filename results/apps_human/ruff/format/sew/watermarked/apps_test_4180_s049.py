N, note = int(input()), 1000

reminder = str(N / note)[-1]
if not int(reminder) == 0:
    reminder = (N // note) + 1
    result = (int(reminder * note)) - N
else:
    result = 0

print(result)
