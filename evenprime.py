num=int(input("Enter the number"))
if num%2==0:
    print("is even",num)
else:
    print("odd",num) 
if num>1:
    for i in range (2,int(num**0.5)+1):
        if num %i==0:
            print(" not prime",num)
        else:
            print("Prime",num)    