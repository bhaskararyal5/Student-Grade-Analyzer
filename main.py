#My frist project after learning pandas ,numpy and matplotlib
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

n=int(input("Enter the number of students: "))
students=[]
marks=[]
subjects=np.array(["English","Nepali","Maths","C","Python","Science"])


for i in range(n):
    total_marks=0
    print(f"Student {i+1}")
    name=input("Enter the name of student: ")
    for j in range(6):
        mark=int(input(f"Enter the mark of the student {i+1} in {subjects[j]}: "))
        total_marks=total_marks+mark
    students.append(name)
    marks.append(total_marks)
    percentage=(total_marks)/6

students=np.array(students)
marks=np.array(marks)
percentage=np.array(percentage)

df = pd.DataFrame({
    "Student": students,
    "Marks": marks,
    "Percantage":percentage
})

def grade(percentage):
    if percentage>=90:
        return "A+"
    elif percentage>=80:
        return "A"
    elif percentage>=70:
        return "B+"
    elif percentage>=60:
        return "B"
    elif percentage>=50:
        return "C"
    else:
        return "F"

df["Grade"]=df["Marks"].apply(grade)

print("   Student Grade Report   ")
print(df)
print("Average Marks:",np.mean(marks))
print("Highest Marks:",np.max(marks))
print("Lowest Marks:",np.min(marks))
print("Average Percentage:",np.mean(percentage))

highest_index = np.argmax(marks)
print("Topper        :", students[highest_index])



plt.bar(df["Student"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

for i, mark in enumerate(df["Marks"]):
    plt.text(i, mark + 1, str(mark), ha="center")

plt.show()