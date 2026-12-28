from functools import reduce

sum_array = lambda a, b: a+b

def main():
    List = []
    n = int(input("Enter the number of iterations: "))

    for i in range(1, n+1):
        j = int(input(f"Enter element {i}: "))
        List.append(j)

    print("User entered list is:", List)

    Rdata = reduce(sum_array, List)
    print("Addition of elements is : ",Rdata)

if(__name__=="__main__"):
    main()

