A, B, C = map(int, input().split())
sound_count = B // A
answer = C if C <= sound_count else sound_count
print(answer)
