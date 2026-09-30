list=[1,2,3,4,5]
for val in list:
    print(val)

veg=["potato","cucumber","ladyfinger","onion"]
for val in veg:
    print(val) 

str="apnacollege"
for chr in str:
    print(chr)
else:
   print( "end of code")

nums=(1,4,9,16,25,36,49,64,81,100,49)
x=49
idx=0
for el in nums:
    if(el==x):
        print("number found at idx,",idx)
        break
    idx+=1