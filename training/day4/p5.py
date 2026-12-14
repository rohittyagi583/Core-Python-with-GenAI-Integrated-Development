class Enrollment:
    def __init__(self, en, edb, ebg):
        self.emp_name = en
        self.emp_DOB = edb
        self.emp_Bgroup = ebg
        print("Enrollment is done")

    def display(self):
        print(f"Emp name is: {self.emp_name}")
        print(f"DOB: {self.emp_DOB}   Blood Group: {self.emp_Bgroup}")


# Creating object with correct arguments
eobj = Enrollment("John", "12-12-1990", "O+")
eobj.display()