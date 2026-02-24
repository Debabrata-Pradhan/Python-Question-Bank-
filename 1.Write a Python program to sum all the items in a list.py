#Write a Python program to sum all the items in a list
while(True):
    try:
        n=int(input("Enter how many numbers you want to sum:"))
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
print("The sum of all numbers is {}".format(sum(lst)))