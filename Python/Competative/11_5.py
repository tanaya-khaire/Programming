def Palindrom(a):
    rev=0
    lastdigit=0
    number=a
    while(a >0):
        lastdigit=a%10
        rev = rev *10+lastdigit
        a= a//10

    if(rev == number):
        return True
    else:
        return False
    
        

                
def main():
    no1= int(input("Enter  number:"))

    iret=Palindrom(no1)
    if(iret==True):
       print("Number is palindrom")
    else:
        print("Number is not palinderom")



if(__name__ =="__main__"):
    main()

