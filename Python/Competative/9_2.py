def ChkGreater(a,b):
    if(a>b):
        print(a,"is greater")
    else:
        print(b,"is greater")
    

def main():
    no1= int(input("Enter 1 st number"))
    no2= int(input("Enter 2 nd number"))

    ChkGreater(no1,no2)

if(__name__ =="__main__"):
    main()

