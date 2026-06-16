set1 = {"aman","abhishek","aman","sachin","rohit","khilendra"}
print(set1)
set1.add("satyarth")
set1.add("vinay")
print(set1)


dict1={"abhishek":60,"aman":80,"sachin":90,"rohit":54}
for i,j in dict1.items():
    if j>=75:
        print(i,"",j,"distinction")
    elif j>=60:
        print(i,"",j,"pass")
    else:
        print(i,"",j,"fail")