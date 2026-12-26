def Factor(a):
    for no in range(1,a+1,1):
        if(a%no == 0):
            print(no,end= " ")
        


def main():
    no = int(input("Enter the Number : "))

    Factor(no)
    

if __name__ =="__main__":
    main()