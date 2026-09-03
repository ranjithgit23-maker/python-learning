a = 40
b = 20
sum = a + b
print (a+b)
sum = a - b
print (a-b)
sum = a * b
print (a*b)
sum = a / b
print (a/b)
sum = a % b
print (a%b) 
sum = a ** b
print (a**b) 
a = int(input("Enter a value for a: "))
b = int(input("Enter a value for b: ")) 
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Remainder:", a % b)
print("Power:", a ** b)
age = int(input("enter your age: "))
is_adult = (age >= 18)
print("Is adult:", is_adult)
age = int(input("Enter your age: "))

print("Age is greater than 18:", age > 18)
print("Age is less than 18:", age < 18)
print("Age is 18 or older:", age >= 18)
print("Age is exactly 18:", age == 18)
print("Age is not 18:", age != 18)
marks = int(input("Enter your marks: "))

print("Marks are greater than or equal to 50:", marks >= 50)
print("Marks are less than 50:", marks < 50)
print("Marks are exactly 50:", marks == 50)
print("Marks are not 50:", marks != 50)
print("Marks are between 50 and 100:", marks >= 50 and marks <= 100)
marks = int(input("Enter your marks: "))
if marks >= 50:
    print("You have passed.")
else:
    print("You have failed.")
marks = int(input("Enter your marks: "))

if marks >= 90 and marks <= 100:
    print("Grade: Excellent")

elif marks >= 75:
    print("Grade: Very Good")

elif marks >= 50:
    print("Grade: Good")

else:
    print("Grade: Fail")