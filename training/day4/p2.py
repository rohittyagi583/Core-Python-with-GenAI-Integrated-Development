class Enrollment:
    name="Rohit Tyagi"
    course="Python Programming"
    duration="6 days"
    status="Enrolled"
obj=Enrollment()
print(obj.name+"\n", obj.course+"\n", obj.duration+"\n", obj.status+"\n")
obj.status="Completed"
print(obj.name+"\n", obj.course+"\n", obj.duration+"\n", obj.status+"\n")
print(Enrollment.status)