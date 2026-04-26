import json

# FILE NAME
FILE_NAME = "database.json"

# INITIAL DATA (your interview data)
initial_data = [
    {"name": "Prince", "age": 14, "favorite_subject": "Physics", "favorite_color": "Red", "favorite_song": "my everything"},
    {"name": "Dean", "age": 14, "favorite_subject": "Physics", "favorite_color": "Red", "favorite_song": "Transform"},
    {"name": "Eagan", "age": 14, "favorite_subject": "PE", "favorite_color": "Blue", "favorite_song": "Fallen"},
    {"name": "Arvee", "age": 14, "favorite_subject": "PE", "favorite_color": "Red", "favorite_song": "Line without a hook"},
    {"name": "Sam", "age": 14, "favorite_subject": "PE", "favorite_color": "Red", "favorite_song": "Goodbye"}
]

# ---------------- CREATE ----------------
def create_data():
    with open(FILE_NAME, "w") as file:
        json.dump(initial_data, file, indent=4)
    print("✅ Data successfully created in database.json")

# ---------------- READ ----------------
def read_data():
    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    print("\n📘 Student Records:\n")
    for student in data:
        print(student)
    print()

# ---------------- UPDATE ----------------
def update_data():
    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    for student in data:
        student["school"] = "PSHS Main Campus"  # change if needed

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

    print("✅ School field added to all students")

# ---------------- DELETE ----------------
def delete_data():
    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    # remove students with red, blue, or yellow
    filtered_data = [
        student for student in data
        if student["favorite_color"].lower() not in ["red", "blue", "yellow"]
    ]

    with open(FILE_NAME, "w") as file:
        json.dump(filtered_data, file, indent=4)

    print("✅ Students with Red, Blue, Yellow removed")

# ---------------- MAIN ----------------
def main():
    create_data()   # CREATE
    read_data()     # READ

    update_data()   # UPDATE
    read_data()     # READ again to check update

    delete_data()   # DELETE
    read_data()     # FINAL CHECK

if __name__ == "__main__":
    main()