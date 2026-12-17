def course_registration():
    courses = set()
    for i in range(1, 6):
        course = input(f"Enter the name of course {i}: ")
        courses.add(course)

    print(f"Registered Courses: {courses}")
    print(f"Total number of uniquecourses registered: {len(courses)}")

course_registration()