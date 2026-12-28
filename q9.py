from functools import reduce

product =lambda a, b: a*b

def main():
    List = []
    n = int(input("Enter the number of iterations: "))
        
    for i in range(1, n+1):
        j = int(input(f"Enter str {i}: "))
        List.append(j)
        
    print("User entered list is:", List)

    Rdata = reduce(product, List)
    print("Product of all elements is : ",Rdata)

if(__name__=="__main__"):
    main()