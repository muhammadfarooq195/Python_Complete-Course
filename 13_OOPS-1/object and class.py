class student:
    #  default constructor
    def __init__(self):
        pass

    # parameterized constructor
    def __init__(self, name,marks):
        self.name=name
        self.marks=marks
        print("adding new student to database")

    # methods=class functions
    def welcome(self):
        print("welcome to the class",self.name)

    def get_marks(self):
        return self.marks
 
s1=student("karan", 90)
print(s1.name , s1.marks)
s1.welcome()
print(s1.get_marks())