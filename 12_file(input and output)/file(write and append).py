# when we use write mode then it will overwrite the existing data in the file.
file=open("demo.txt", "w")
file.write("i want to learn javascript tomorrow.  123")
file.close()

# when we use append mode then it will add the data at the end of already existing data in the file.
file=open("demo.txt", "a")
file.write("\nthen i will move to CSS.")
file.close()

# if we write and append the unknown file then it will create a new file and write the data in it.

file=open("sample.txt", "w")
file.write("\nthen i will move to HTML.")
file.close()

file=open("sample.txt", "a")
file.write("\nthen i will move to HTML.")
file.close()