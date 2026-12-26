import math
def Area(r):
    
    area = math.pi*r*r 
    return area


def main():
    rad = int(input("Enter the radius : "))
    
    iret=Area(rad)
    print("Area of circle is:",iret)

if __name__ =="__main__":
    main()