def student_management_system():
    students = []

    for i in range(1, 4):
        name = input(f"Enter the name of student {i}: ")
        age = int(input(f"Enter the age of student {i}: "))
        course = input(f"Enter the course of student {i}: ")
        marks = int(input(f"Enter the marks of student {i}: "))

        students.append({
            "name": name,
            "age": age,
            "course": course,
            "marks": marks
        })

    total = 0

    for student in students:
        print(
            f"Name: {student['name']}, "
            f"Age: {student['age']}, "
            f"Course: {student['course']}, "
            f"Marks: {student['marks']}"
        )

        total += student["marks"]

    average = total / len(students)

    highest_student = max(students, key=lambda student: student["marks"])

    print(f"\nAverage marks: {average}")
    print(
        f"Highest marks: {highest_student['marks']} "
        f"by {highest_student['name']}"
    )

    return students


student_management_system()