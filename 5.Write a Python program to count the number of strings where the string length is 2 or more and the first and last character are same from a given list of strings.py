#Write a Python program to count the number of strings where the string length is 2 or more and the first and last character are same from a given list of strings
while (True):
    try:
        n=int(input("Enter how many strings you have:"))
        if n<=0:
            print("Don't Enter negative values and Zeros")
        if n>0:
            break
    except ValueError:
        print("Enter only natural numbers")
lst=[]
for i in range(1,n+1):
    lst.append(input("Enter {} value:".format(i)))
k=0
for j in lst:
    if (j[0]==j[-1] and len(j)>=2):
        k+=1
print(k)