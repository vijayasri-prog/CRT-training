
'''
Files helps store data permanently

File Handling:
it is a process of 
1.creating files
2.reading the files
3.writing the files
4.updating the files
using python

why file handling?
data disappears after the program


Type of files ???
  text files
1. .txt
2. .csv
3. .py
4. .json

Binary files:
1.images
2.videos
3.pdf's

#opening the files
Syntax:
file = open("Filename","mode")


mode        meaning
r              read
w              write
a              append
x              create
r+             read+write
a+             append+write
w+             write+read
rb             read binary
wb             write binary

'''
#r - will tell to python that line does'nt have any escaping characters
file = open(r"C:\Users\Vijaya Lakshmi\Desktop\vijaya .vs\lists\subarray_subsequence\recursion\objectorientatedopps\filehandling\data.txt","r")
data = file.read()
print(data)
file.close()
try:
    file = open(r"C:\Users\Vijaya Lakshmi\Desktop\vijaya .vs\lists\subarray_subsequence\recursion\objectorientatedopps\filehandling\data.txt","r")
    data = file.read()
    print(data)
    file.close()
except FileNotFoundError as e:
    print("no file found",e)

#write mode - w 
file = open(r"C:\Users\Vijaya Lakshmi\Desktop\vijaya .vs\lists\subarray_subsequence\recursion\objectorientatedopps\filehandling\data.txt","w")
file.write("Hello students")
file.close()

#creates file if not exist
#delete the old and add new content

#append - mode: adds the data at end 
file = open(r"C:\Users\Vijaya Lakshmi\Desktop\vijaya .vs\lists\subarray_subsequence\recursion\objectorientatedopps\filehandling\data.txt","a")
file.write("\nHow are you")
file.close()

#create mode -X
#file = open("newfile.txt","x")
#gives fileexistserror if already available

#Read()
file = open("newfile.txt","r")
print(file.read())
file.close()
#readline()
file = open("newfile.txt","r")
print(file.readline())
file.close()
#3. readlines()-reads multiple lines
file = open("newfile.txt","r")
lines = file.readlines()
print(lines)
file.close()
#readlines --> converts to list

#writ()---> writes the data to file
file = open("newfile.txt","w")
file.write("Manish\n")
file.write("rahu\n")
file.close()

#writelines():writes list data 
names = [
    "rahul\n",
    "anjali\n",
    "rajesh"
]
file = open("newfiles.txt","w")
file.writelines(names)
file.close()

#pointer methods:
# returns the current cursor position
#tell()
file = open("newfiles.txt","r")
print(file.tell())
file.read(5)
print(file.tell)
file.close()

#seek(): moves the cusor position
file = open("newfiles.txt","r")
file.seek(3)
print(file.read())
file.close()

#with open()
with open("newfiles.txt","r") as file:
    print(file.read())
#automatic closing

#student record system
name = input("Enter student name:")
marks = input("Enter marks")
with open("newfile.txt","a") as file:
    file.write(name + " "+ marks + "\n")
print("record saved")


