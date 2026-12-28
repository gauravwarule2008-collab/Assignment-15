square = lambda Data: Data * Data

def main():
    List = []
    n = int(input("Enter the number of iterations: "))

    for i in range(n):
        j = int(input("Enter the number: "))
        List.append(j)

    print("User entered list is:", List)
    Mdata = list(map(square, List))

    print("Square of each element is:", Mdata)


if __name__ == "__main__":
    main()
