import sys

def c_to_f(c):
    return (c * 9/5) + 32

if __name__ == "__main__":
    if len(sys.argv) == 2:
        c = float(sys.argv[1])
    else:
        c = 0
    print(c_to_f(c))