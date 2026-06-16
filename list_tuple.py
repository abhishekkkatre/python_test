list1 = ["balaghat","lalburra","bhopla","indore","jabalpur","seoni","pune","nagpur"]
print("first 4 cities:-", list1[:4])
print("last 4 cities:-", list1[-4:])
list1.append("mumbai")
print("new list :-", list1)
list1.remove("balaghat")
print("remove first cities:-", list1)
tup1 = tuple(list1)
print(tup1)