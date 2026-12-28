even_counter = lambda data : data%2==0

def main():
    List = []
    n = int(input("Enter the number of iterations: "))

    for i in range(1, n+1):
        j = int(input(f"Enter element {i}: "))
        List.append(j)

    print("User entered list is:", List)

    Fdata = list(filter(even_counter, List))

    print("Even numbers are:", Fdata)
    print("Total even numbers are:", len(Fdata))

if __name__ == "__main__":
    main()
