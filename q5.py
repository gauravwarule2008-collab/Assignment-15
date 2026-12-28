from functools import reduce

maximum = lambda a, b: a if a > b else b
def main():
    List = []
    n = int(input("Enter the number of iterations: "))

    for i in range(1, n+1):
        j = int(input(f"Enter element {i}: "))
        List.append(j)

    print("User entered list is:", List)

    Rdata = reduce(maximum, List)

    print("Maximum element is:", Rdata)

if __name__ == "__main__":
    main()
