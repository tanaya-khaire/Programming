def Factorial(a):
    result=1
    for i in range(1,a+1,1):
        result =result*i
    return result
        
def main():
    no1= int(input("Enter 1 st number:"))

    iret=Factorial(no1)
    print("Factorial of numbers :",iret)



if(__name__ =="__main__"):
    main()

