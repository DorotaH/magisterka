
def main():
	n, r = list(map(int, input().split()))
	return r if n >= 10 else r + (100 * (10 - n))
	

def __starting_point():
    print(main())


__starting_point()
