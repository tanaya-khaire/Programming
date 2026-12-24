def ChkDivisible(a):
    if((a%3 and a%5)==0):
        return True
    else:
        return False

    

def main():
    no1= int(input("Enter 1 st number:"))

    iRet=ChkDivisible(no1)
    if(iRet == True):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5 ")

if(__name__ =="__main__"):
    main()

