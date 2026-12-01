def main ():
    print_column(3)
    print_row(4)


def print_column(height):
    for _ in range(3):
        print("#")

def print_row(width):
    for _ in range(1):
        print("#"*width)

main()