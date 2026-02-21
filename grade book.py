students=["Raj","Priya","Amit","Sneha","Karan"]
marks={
    "Raj" :{"Math":85,"Science":78,"English":90},
    "Priya" :{"Math":92,"Science":88,"English":85},
    "Amit" :{"Math":70,"Science":75,"English":68},
    "Sneha" :{"Math":95,"Science":90,"English":92},
    "Karan":{"Math":80,"Science":82,"English":78}  
}
subjects=("Math","Science","English")
#print All Students
print(f"All Students: {students}")
# first 3 students(use slicing)
print(f"First 3 Students: {students[:3]}\n")
#to store unique grades
unique_grade=set()

#top studnet
top_student=""
highest_average=0

#calculate average

for student in students:
    total = sum(marks[student][subject] for subject in subjects)
    average=total/len(subjects)
     #Grade
    if average>=85:
        grade="A"
    elif average>=70:
        grade="B"
    else:
        grade="C" 
    unique_grade.add(grade)

    print(f"{student} - Average: {average : .2f} - Grade : {grade}") 

    #top student
    if average > highest_average:
        highest_average=average
        top_student=student  
print()        
print(f"Top Student : {top_student}")
print(f"Unique Grades: {unique_grade}")       



 








