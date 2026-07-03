def Addition(a,b):
    c=a+b
    return c

def Sub(a,b):
    c=a-b
    return c

def Mul(a,b):
    c=a*b
    return c
   
def main():

    N = int(input("Enter the value: "))
    Y=  int(input("Enter the value: "))

    Ret = Addition(N,Y)
    
    print("Addition number is:", Ret)

    Ret = Sub(N,Y)
    
    print("Subsctraction number is:", Ret)
    Ret = Mul(N,Y)
    
    print("Multiplication number is:", Ret)

if __name__ == "__main__":
    main()