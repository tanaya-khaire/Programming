import math
def Chkperfect(a):
    sum=0
    for i in range(1,a,1):
        if(a%i ==0):
            sum=sum+i
    if(sum==a):
        return True
    else:
        return False
        
    


def main():
    no = int(input("Enter the no : "))
    
    iret=Chkperfect(no)
    if(iret==True):
        print("perfect number")
    else:
        print("Not perfect")
    

if __name__ =="__main__":
    main()