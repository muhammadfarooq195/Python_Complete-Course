# WAP to input user's first name and last name, then print:

# Full name
# Full name ki length
# Letter a kitni baar aaya hai
# Letter n kitni baar aaya hai
a=input("enter your first name:")
b=input("enter your last name:")
fullname= a+" " +b
print("fullname:" ,fullname)
print(len(fullname))
print(fullname.count("a"))