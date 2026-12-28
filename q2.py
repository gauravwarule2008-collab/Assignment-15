chk_even = lambda n: (n%2==0)

def main():
    List = []
    n = int(input("Enter the number of iterations: "))

    for i in range(n):
        j = int(input("Enter the number: "))
        List.append(j)

    print("User entered list is:", List)
    Fdata = list(filter(chk_even,List))
    print("List of even numbers is : ",Fdata)

if(__name__=="__main__"):
    main()