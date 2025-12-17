num1=int(input("Enter a number "))
num2=int(input("Enter a number "))
num3=int(input("Enter a number "))

a=num1
num1=num3
num3=num2
num2=a

print("After swapping first number is: ", num1)
print("After swapping second number is: ", num2)
print("After swapping third number is:", num3)
