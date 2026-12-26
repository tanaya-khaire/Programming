def Reverse(a):
    rev=0
    lastdigit=0
    while(a >0):
        lastdigit=a%10
        rev = rev *10+lastdigit
        a= a//10

    return rev
        

                
def main():
    no1= int(input("Enter  number:"))

    iret=Reverse(no1)
    print( "reversed number is:" ,iret)
    



if(__name__ =="__main__"):
    main()

