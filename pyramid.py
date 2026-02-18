def main():
    while True:
        maxnum = int(input("enter the maximum number of characters in the pyramid: "))
        if maxnum % 2 == 0:
            maxnum = int(input("Enter an odd number"))
            break
    choice = str(input("enter the character for pyramid"))
    maxspace = (maxnum - 1) //2
    charnum = 0
    for i in range((maxnum + 1 ) //2) :
        for s in range(maxspace):
            print(" ",end= " ")
        for c in range(charnum + 1):
            print(choice, end=" ")
        charnum +=2
        maxspace -=1
        print()
main()



                


 