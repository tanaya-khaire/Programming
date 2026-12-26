def Chk(ch):
    if((ch == 'a' or ch == 'e' or ch=='i' or ch=='o' or ch == 'u')
       or (ch == 'A' or ch == 'E' or ch=='I' or ch=='O' or ch == 'U')):
        return True
    else:
        return False


def main():
    character = input("Enter the character : ")

    iret=Chk(character)
    if( iret== True):
        print("It is vowel")
    else:
        print("It is consonant")

if __name__ =="__main__":
    main()