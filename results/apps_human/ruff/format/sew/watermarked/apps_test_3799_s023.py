S = input()
start_end, odd = (S[0] == S[-1]), (len(S) % 2)
print("First" if (start_end and not odd) or (not start_end and odd) else "Second")
