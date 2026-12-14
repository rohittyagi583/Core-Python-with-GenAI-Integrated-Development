class Enrollment:
    name=""
    dob=""
obj1=Enrollment()
obj2=Enrollment()
obj1.name="Rohit"
obj1.dob="16-01-2004"
obj2.name="Ankit"
obj2.dob="20-05-2003"
print(obj1.name+"\n", obj1.dob+"\n")
print(obj2.name+"\n", obj2.dob+"\n")
Enrollment.blood=""
obj1.blood="O+"
print(obj1.name+"\n", obj1.dob+"\n", obj1.blood+"\n")
obj2.blood="A+"
print(obj2.name+"\n", obj2.dob+"\n", obj2.blood+"\n")