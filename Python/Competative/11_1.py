def Prime(a):
    for i in range(2,a):
        if(a%i==0):
            return False
    return True

                
def main():
    no1= int(input("Enter  number:"))

    iret=Prime(no1)
    if (iret == False):
        print("It is not prime number")
    else:
        print("It is prime number")



if(__name__ =="__main__"):
    main()

