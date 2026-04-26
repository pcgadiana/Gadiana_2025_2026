students = []

# given data
data = [
    {"name": "Prince", "age": 14, "favorite_subject": "Physics", "favorite_color": "Red", "favorite_song": "my everything"},
    {"name": "Dean", "age": 14, "favorite_subject": "Physics", "favorite_color": "Red", "favorite_song": "Transform"},
    {"name": "Eagan", "age": 14, "favorite_subject": "PE", "favorite_color": "Blue", "favorite_song": "Fallen"},
    {"name": "Arvee", "age": 14, "favorite_subject": "PE", "favorite_color": "Red", "favorite_song": "Line without a hook"},
    {"name": "Sam", "age": 14, "favorite_subject": "PE", "favorite_color": "Red", "favorite_song": "Goodbye"}
]

# CREATE (add to list)
for student in data:
    students.append(student)

# READ (print all)
print("📘 Student List:\n")
for s in students:
    print("Name:", s["name"])
    print("Age:", s["age"])
    print("Subject:", s["favorite_subject"])
    print("Color:", s["favorite_color"])
    print("Song:", s["favorite_song"])
    print("-" * 20)

# UPDATE (add school field)
for s in students:
    s["school"] = "PSHS"

print("\n📘 After Adding School:\n")
for s in students:
    print(s)
    print("-" * 20)

# DELETE (remove red, blue, yellow)
i = 0
while i < len(students):
    color = students[i]["favorite_color"].lower()
    if color == "red" or color == "blue" or color == "yellow":
        students.pop(i)
    else:
        i += 1

print("\n📘 After Deletion:\n")
for s in students:
    print(s)
    print("-" * 20)