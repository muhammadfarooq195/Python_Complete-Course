# | Character | Meaning                                                         |
# | --------- | --------------------------------------------------------------- |
# | `'r'`     | open for reading (default)                                      |
# | `'w'`     | open for writing, truncating the file first                     |
# | `'x'`     | create a new file and open it for writing                       |
# | `'a'`     | open for writing, appending to the end of the file if it exists |
# | `'b'`     | binary mode                                                     |
# | `'t'`     | text mode (default)                                             |
# | `'+'`     | open a disk file for updating (reading and writing)             |


# The argument mode points to a string beginning with one of the following sequences (Additional characters may follow these sequences.):

# ```text
# 'r'    Open text file for reading. The stream is positioned 
#        at the beginning of the file.

# 'r+'   Open for reading and writing. The stream is positioned 
#        at the beginning of the file.

# 'w'    Truncate file to zero length or create text file for writing. 
#        The stream is positioned at the beginning of the file.

# 'w+'   Open for reading and writing. The file is created if it does not exist, 
#        otherwise it is truncated. The stream is positioned at the beginning of the file.

# 'a'    Open for writing. The file is created if it does not exist. 
#        The stream is positioned at the end of the file.

# 'a+'   Open for reading and writing. The file is created if it does not exist. 
#        The stream is positioned at the end of the file.
# ```


file = open("demo.txt", "r")
data=file.read()
print(data)



line1=file.readline()
print(line1)

line2=file.readline()
print(line2)

file.close()
