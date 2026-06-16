import json

students = [
    {"name": "rahul", "age": 20, "city": "bhopal", "course": "AIML", "marks": 85},
    {"name": "priya", "age": 21, "city": "indore", "course": "CSE", "marks": 65},
    {"name": "rohan", "age": 19, "city": "delhi", "course": "IT", "marks": 75},
    {"name": "sneha", "age": 22, "city": "mumbai", "course": "ECE", "marks": 90}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    data = json.load(file)
    
print("students with marks > 70:-")
for student in data:
    if student["marks"] > 70:
        print(student["name"], "-", student["marks"])

print("total students:", len(data))