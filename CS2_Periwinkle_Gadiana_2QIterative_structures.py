print("Welcome to the Fun With Numbers App!")

age = 0
total_sum = 0

while True:
    try:
        age = int(input("Hi there! Please enter your age: "))
        if age < 1:
            print("Oops! Please enter a positive whole number. Try again.")
        else:
            break
    except ValueError:
        print("That doesn't look like a number. Please try again!")

for num in range(1, age + 1):
    total_sum += num

print(f"\nThe sum of all numbers from 1 to {age} is: {total_sum}")


