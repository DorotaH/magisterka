s = input().strip()
a, n = s.count('a'), len(s)

l = (a + n) // 2
word = s[:l]
gen = word + word.replace('a', '')

if not gen == s:
    print(":(")
else:
    print(word)


