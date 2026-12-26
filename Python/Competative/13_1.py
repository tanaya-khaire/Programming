def display(a,b):
    
    area = a*b 
    return area


def main():
    len = int(input("Enter the length : "))
    breadth=int (input("Enter breadth :"))
    
    iret=display(len,breadth)
    print("Area of rectangle is:",iret)

if __name__ =="__main__":
    main()