#Program to calculate the sum of the given digits
num1=input("Enter the number")
sum=0
for x in range(0,int(num1)):
    sum=sum+int(x)
print(sum)