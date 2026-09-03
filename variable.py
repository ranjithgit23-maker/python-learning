name = "ranjit"
age = 21
height = 5.8
is_intern = True

print("My name is", name, "and my age is", age, "and my height is", height, "and I am an intern:", is_intern)

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("My name is", name, "and my age is", age)

height = float(input("Enter your height: "))
print("My height is", height)

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
is_intern = input("Are you an intern? (True/False): ").lower() == 'true'
print("My name is", name, "and my age is", age, "and my height is", height, "and I am an intern:", is_intern)