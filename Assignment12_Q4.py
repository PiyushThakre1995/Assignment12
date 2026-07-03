def SequenceNumber(Value1):
    result = ""

    for i in range(Value1, 0, -1):  

        result = result+str(i)+"  "

    return result  
         
def main():

    N = int(input("Enter the value: "))

    Ret = SequenceNumber(N)

    print("Sequence number is:", Ret)

if __name__ == "__main__":
    main()