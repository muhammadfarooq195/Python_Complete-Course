class student:
    def __init__(self, name, mark1 ,mark2,mark3):
        self.name=name
        self.mark1=mark1
        self.mark2=mark2
        self.mark3=mark3

    @staticmethod
    def hello():
        print("Hello welcome to the class")

    def get_average(self):
        return (self.mark1+self.mark2+self.mark3)/3

s1=student("karan",64,56,48)
print("hi",s1.name , "your average score is " ,s1.get_average())
s1.hello()