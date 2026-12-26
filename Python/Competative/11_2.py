def CntDigits(a):
    Cnt=0
    lastdigit=0
    while(a >0):
        lastdigit=a%10
        Cnt =Cnt+1
        a= a//10

    return Cnt
        

                
def main():
    no1= int(input("Enter  number:"))

    iret=CntDigits(no1)
    print( "Numbers of digits are:" ,iret)
    



if(__name__ =="__main__"):
    main()

