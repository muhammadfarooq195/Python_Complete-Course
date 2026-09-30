a=input("First Name:")
b=input("last Name:")
age=input("your Age")
fullname=a+" "+b
print("FULL NAME:", fullname)
print("LENGTH OF NAME:",(len(fullname)))

eng=int(input("eng MARKS:"))
math=int(input("math MARKS:"))
science=int(input("science MARKS:"))
com=int(input("com MARKS:"))
urdu=int(input("urdu MARKS:"))

marks=[eng,math,science,com,urdu]
print(marks)
print("total marks:",sum(marks))
print("maximum marks:",max(marks))
print("minimum marks:",min(marks))

percentage=(sum(marks)/500)*100
print("Percentage:",percentage)
if(percentage>=90):
    print("Grade A")
elif(percentage>=80):
    print("Grade B")
elif(percentage>=70):
    print("Grade C")
elif(percentage>=60):
    print("Grade D")
else:
    print("fail")

if(percentage>=60):
    print("PASS")
else:
    print("fail")