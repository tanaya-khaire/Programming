def operation(a,b):
    print("Addition is:", a+b)
    print("Substraction is:" ,a-b)
    print("Multiplication is",a*b)
    print("Division is:",a/b)
    


def main():
    no1 = int(input("Enter the first  Number : "))
    no2 = int(input("Enter the  second Number : "))

    operation(no1,no2)
    

if __name__ =="__main__":
    main()