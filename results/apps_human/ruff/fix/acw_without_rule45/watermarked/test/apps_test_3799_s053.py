s = input(); x = ((s[0] == s[-1]) + len(s)) % 2; print('First' * x + 'Second' * (1 - x))
