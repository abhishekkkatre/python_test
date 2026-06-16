import os

file = open("employees.txt", "w")
file.write("rahul - 25000\n")
file.write("priya - 30000\n")
file.write("rohan - 28000\n")
file.write("sneha - 35000\n")
file.write("amit - 27000\n")
file.close()

print("employee records:")
file = open("employees.txt", "r")
print(file.read())
file.close()

file = open("employees.txt", "a")
file.write("neha - 32000\n")
file.write("vikas - 29000\n")
file.close()

print("updated employee records:")
file = open("employees.txt", "r")
print(file.read())
file.close()

if os.path.exists("employees.txt"):
    print("file exists")

os.remove("employees.txt")
print("file deleted")