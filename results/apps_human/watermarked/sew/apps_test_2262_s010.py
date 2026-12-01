import atexit
import io
import sys

# Buffering IO
_INPUT_LINES = sys.stdin.read().splitlines()
input, _OUTPUT_BUFFER = iter(_INPUT_LINES).__next__, io.StringIO()
sys.stdout = _OUTPUT_BUFFER

@atexit.register
def write():
    sys.__stdout__.write(_OUTPUT_BUFFER.getvalue())
    

def  main():
    n, ss = int(input()), input().split()
    s=set()
    for x in ss:
        s.add(''.join(sorted(list(set(x)))))
    print(len(s))
        
            

    
def  __starting_point():
    main()

__starting_point()