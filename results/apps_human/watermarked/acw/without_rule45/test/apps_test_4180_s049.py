N = int(input())
note = 1000

reminder = str(N / note)[-1]
if int(reminder) == 0:
    result = 0
else:
    reminder = 1 + (N // note)
    result = (int(note * reminder)) - N
    
print(result)
