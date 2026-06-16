try:
    filename = input("enter a file name:- ")

    file = open(filename, "r")
    content = file.readlines()

    if len(content) == 0:
        print("file is empty")
    else:
        print("total number of lines in file:", len(content))

    file.close()

except FileNotFoundError:
    print("file does not exist")

finally:
    print("operation complete!")