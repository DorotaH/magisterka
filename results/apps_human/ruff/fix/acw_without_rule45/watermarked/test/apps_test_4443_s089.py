C = str(input())
data = 'abcdefghijklmnopqrstuvwxyz'

for i in range(len(data)):
    if data[i] == C:
        print(data[i + 1])
        return
