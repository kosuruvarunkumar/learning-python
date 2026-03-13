# Simple print statement
# print("Hi This is first program \n")

# # print while taking an input
# print("Hello " + input("Enter your First name: ") + " " + input("Enter your last name: "))

# # create a variable to store and string concatenation
# name = input("Enter you name: ")
# print("Hello, " + name)

# # len() function for finding the length of a string
# print(len(name))

# print(len(input("Enter your name")))

# Split above code into variables and print variables
name = input("Enter your name: ")
name_len = len(name)

# The below line of code will cause TypeError
# TypeError: can only concatenate str (not "int") to str
print("Name: " + name + ", Length of the name: " + str(name_len))
    