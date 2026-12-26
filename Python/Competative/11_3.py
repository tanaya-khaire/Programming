def SumDigits(a):
    Sum=0
    lastdigit=0
    while(a >0):
        lastdigit=a%10
        Sum =Sum+lastdigit
        a= a//10

    return Sum
        

                
def main():
    no1= int(input("Enter  number:"))

    iret=SumDigits(no1)
    print( "Sum of digits are:" ,iret)
    



if(__name__ =="__main__"):
    main()

