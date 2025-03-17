class SCHOOL:
    def __init__(self, firstname, lastname, studentnumber, mathnumber):
        self.firstname = firstname
        self.lastname = lastname
        self.studentnumber = studentnumber
        self.mathnumber = mathnumber

    def display(self):
        print(self.firstname, self.lastname, self.studentnumber, self.mathnumber)
