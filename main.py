# with open("a_file.txt", "r") as file:
#     file.read() --> FileNotFound

# try:
#     file = open("a_file.txt")
#     a_dictionary = {"key":"value"}
#     print(a_dictionary["key"])

#in case we get error in try block
# except FileNotFoundError:
#     file = open("a_file.txt", "w")
#     file.write("Something")

#in here, we get hold of the error message
#the error message is for the non-existent key that e tried to print
#so in here we get hold of that key as variable to distinguish it
# except KeyError as error_message:
#     print(f"the key {error_message} doesn't exist")

#if everything went okay in try block
# else:
#     content = file.read()
#     print(content)

#this part of code runs no matter what happens
# finally:
#     raise TypeError("This is an error I made up")
    # file.close()
    # print("file was closed")

height = float(input("Height: "))
weight = int(input("Weight: "))

bmi = height / height ** 2
print(bmi)

if height > 3:
    raise ValueError("Human Height should not be over 3 meters")