marks={}
x=int(input("number of chem : "))
x=int(input("number of phy: "))
x=int(input("number of bio: "))

marks.update({"che":x})
marks.update({"phy":x})
marks.update({"bio":x})
print(marks)