def Even(a):
    for i in range(1,a+1):
        if(i%2 == 0):
            print(i,end =" ")
                
def main():
    no1= int(input("Enter  number:"))

    Even(no1)



if(__name__ =="__main__"):
    main()

