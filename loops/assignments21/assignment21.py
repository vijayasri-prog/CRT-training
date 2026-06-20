'''
A school wants to analyze Student results using oops
Create a base class Student with the following private attributes:
__name
__marks → list of marks in subjects
Provide getter methods to access the data.
Create a derived class ResultAnalyzer that inherits from Student .
The derived class must perform the following operations:
Find the average marks.
Find the highest mark.
Count how many subjects have marks greater than or equal to 50.
Reverse the student name using string slicing.
Implement the following methods:
get_average()
get_highest()
count_passed_subjects()
reverse_name()
Input Format
First line contains student name
Second line contains integer N representing number of subjects
Third line contains N space-separated integers representing marks
Output Format
Print in the following format:
• 
• 
1. 
2. 
3. 
4. 
• 
• 
• Name: <name>
Reversed Name: <reversed_name>
Average: <average>
Highest: <highest_mark>
Passed Subjects: <count>
Constraints
1 <= N <= 20
0 <= marks[i] <= 100
Sample Input
Rahul
5
67 45 89 90 56
Sample Output
Name: Rahul
Reversed Name: luhaR
Average: 69.4
Highest: 90
Passed Subjects: 4
'''
class Student:
    
