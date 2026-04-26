students = []

data = [
    ["Prince", 14, "Red", "Physics", "my everything"],
    ["Dean", 14, "Red", "Physics", "Transform"],
    ["Eagan", 14, "Blue", "PE", "Fallen"],
    ["Arvee", 14, "Red", "PE", "Line without a hook"],
    ["Sam", 14, "Red", "PE", "Goodbye"]
]

# Loop through data and store in dictionaries
for info in data:
    student = {
        "name": info[0],
        "age": info[1],
        "section": info[2],
        "subject": info[3],
        "favorite_song": info[4]
    }
    students.append(student)

# Print all student records
print("📘 Class Directory:\n")

for student in students:
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Section:", student["section"])
    print("Subject:", student["subject"])
    print("Favorite Song:", student["favorite_song"])
    print("-" * 30)