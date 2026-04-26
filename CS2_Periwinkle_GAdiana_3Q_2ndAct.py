students = []

for i in range(3):
    print()
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    grade = int(input("Enter grade: "))

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }

    students.append(student)

print("\nClass Directory:")
for student in students:
    print(f"{student['name']} | Age: {student['age']} | Grade: {student['grade']}")
