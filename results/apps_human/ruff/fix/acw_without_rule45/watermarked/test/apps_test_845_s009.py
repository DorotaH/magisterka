letters = list('qwertyuiopasdfghjkl;zxcvbnm,./')
i = 1 if input() == 'L' else -1
output = ''.join(letters[i + letters.index(c)] for c in input())
print(output)
