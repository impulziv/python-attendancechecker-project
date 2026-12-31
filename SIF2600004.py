student_name = input("Enter student name: ")
students_course = input("Enter student's course: ")
total_classes_held = int(input("Enter total number of classes held: "))
classes_attended = int(input("Enter number of classes attended: "))
attendance_percentage = (classes_attended / total_classes_held) * 100
print("Student has attended", attendance_percentage, "% of classes")
if attendance_percentage >= 75:
    print("Allowed for exam")
else:
    print("Not allowed for exam")
