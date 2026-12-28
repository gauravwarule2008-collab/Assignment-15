str_chk = lambda str:(len(str)>5)
    
def main():
    List = []
    n = int(input("Enter the number of iterations: "))
    
    for i in range(1, n+1):
        j = input(f"Enter str {i}: ")
        List.append(j)
    
    print("User entered list is:", List)
    Fdata = list(filter(str_chk,List))
    print("List of string which has len greater than 5 : ",Fdata)
    
if(__name__=="__main__"):
    main()