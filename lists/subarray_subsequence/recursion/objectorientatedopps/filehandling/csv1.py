'''
comma separated values
used : excel,reports,databases

name,age,branch
manish,22,ds
rahul,22,cse
'''
import csv
with open("students.csv","w",newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Age","Branch"])
    writer.writerow(["rahul",23,"CSE"])
    writer.writerow(["Sravani",24,"CSE"])

#Read CSV
with open("students.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
'''
#binary file handling
file = open("Image.jpeg","rb")
data = file.read()
print(data)
file.close()
'''
# task 1 : count word in a file 
# with open("data.txt","r")






# task 2 count the lines in a file 
# lines = len(file.readlines())
#print(lines)
with open("students.csv","r") as file:
    lines = len(file.readlines())
    file.read()
    file.close()
    print()

# task 3: search a word in a file
'''
word = input("Enter the word")
with open("data.txt","r") as file:
    content = file.read()
    if word in content:
        print("Word Found")
    else:
        print(No word)
'''
# task 4: copy one file to another
import csv
with open("students.csv", "r") as f1:
    with open("copy.csv", "w", newline="") as f2:
        for row in csv.reader(f1):
            csv.writer(f2).writerow(row)
print("File Copied")

#task 4: count the characters in a file 
with open("students.csv","r") as file:
    count = file.read()
    print("total characters:",len(count))

'''
Student Record Management:
A college wants 


'''
'''
1.accept student_name and marks
2.store records in a file
named students.txt
3.display all records
4.handle file exceptions 

'''
class StudentManager:
    def add_student(self):
        try:
            name = input("Nmae:")
            marks = input("marks:")
            with open("students.txt","a") as file:
                file.write(name + " " + marks)
            print("records adden")
        except Exception as e:
            print(e)
        def display_records(self):
            try:
                with open("students.txt","r") as file:
                    content = file.read()
                    print("student records:")
                    print(content)
            except FileNotFoundError as e:
                print(e)
obj = StudentManager()
obj.add_student()
obj.display_records 

 
 

    

        
    