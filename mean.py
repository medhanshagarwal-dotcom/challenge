mean1=int(input("Enter incorrect mean "))
wrong=int(input("Enter the misread number "))
correct=int(input("Enter the correct number "))
terms=int(input("Enter number of Terms "))

sum=(mean1*terms)+(correct-wrong)
mean2=sum/terms

print("correct mean is: ", mean2)