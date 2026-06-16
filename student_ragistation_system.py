class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass
try:
    name = input("enter student name:-")
    age = int(input("enter age: "))
    marks = float(input("enter marks:-"))

    if age < 15 or age > 30:
        raise InvalidAgeError("age must be between 15 and 30.")

    if marks < 0 or marks > 100:
        raise InvalidMarksError("marks must be between 0 and 100")

    print("student registered successfully")

except InvalidAgeError as e:
    print("invalidAgeError:-", e)

except InvalidMarksError as e:
    print("invalidMarksError:-", e)

except ValueError:
    print("please enter valid numeric values for age and marks")

finally:
    print("registration process completed")