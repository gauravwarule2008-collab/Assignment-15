divisible = lambda Data : Data%3==0 and Data%5==0

def main():
    List = []
    n = int(input("Enter the number of iterations: "))
    
    for i in range(1, n+1):
        j = int(input(f"Enter element {i}: "))
        List.append(j)
    
    print("User entered list is:", List)
    Fdata = list(filter(divisible, List))
    print("List of numbers divisible by 3 and 5 : ",Fdata)

if(__name__=="__main__"):
    main()