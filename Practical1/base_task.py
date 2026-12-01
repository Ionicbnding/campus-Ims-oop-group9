from student import StudentProfile



#student prof
student = StudentProfile("Messi", 10, 100)
student2 = StudentProfile("Ebombay", 16, 100)

student.add_points(20)
student.add_points(15)

student2.add_points(13)
student2.add_points(25)

print(student.get_current_score())
#Result should be 35
print(student2.get_current_score())
#Result should be 38



from essay_task import Essay

# Create an essay
essay1 = Essay("Importance of Education", 100, 500)

# Submit essay
essay1.submit_work(600)

# Grade essay
essay1.grade_work()

# Display details
essay1.get_details()