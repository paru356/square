import sys

def square_cube(num):
    return num*num, num*num*num

if __name__ == "__main__":
    try:
        num = int(sys.argv[1])
    except IndexError:
        num = int(input("Enter number: "))

    sq, cu = square_cube(num)
    print("Square:", sq)
    print("Cube:", cu)
