import sys

mem = {}


def palindrome_set_counts(string):
    if string == "":
        return True

    counts = {}
    for letter in string:
        if letter not in counts:
            counts[letter] = 0
        counts[letter] += 1
        counts[letter] %= 2

    return sum(value for key, value in list(counts.items()))


def who_wins():
    results = [1, 1, -1, 1]
    results.extend(-1 * results[i - 1] for i in range(4, 2000000))
    return results


counts = palindrome_set_counts(sys.stdin.readline().strip())
print("First" if who_wins()[counts] == 1 else "Second")
        
