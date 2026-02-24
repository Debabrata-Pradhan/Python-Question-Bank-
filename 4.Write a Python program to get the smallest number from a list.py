#Write a Python program to get the smallest number from a list
while(True):
    try:
        n=int(input("Enter how many numbers you want to put in a list:"))
        if(n<=0):
            print("Please don't write -ve and Zeros")
        if (n > 0):
            break
    except ValueError:
        print("Please write only numbers")
lst=[]
for i in range(1,n+1):
    while(True):
        try:
            j=float(input("Enter {} value:".format(i)))
            lst.append(j)
            break
        except ValueError:
            print("Enter only numbers")
print("Given numbers are {}".format(lst))
print("The largest number is {}".format(min(lst)))