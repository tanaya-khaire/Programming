def Display(a):
    result=0
    for i in range(1,a+1,1):
        result =result+i
    return result
        
def main():
    no1= int(input("Enter 1 st number:"))

    iret=Display(no1)
    print("Sum of numbers :",iret)



if(__name__ =="__main__"):
    main()

