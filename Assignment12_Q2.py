def Factor(a):
    c = ""
    for i in range(1, a + 1): 
        if a % i == 0:        
            c= c+str(i)+" "
    return c

def main():
    N = int(input("Enter the value: "))
    Ret = Factor(N)
    print("Factors :", Ret)

if __name__ == "__main__":
    main()