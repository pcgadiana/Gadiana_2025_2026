import json
# ============== FILE OPERATIONS ==============
def load_data():
    """Load data from database.json"""
    try:
        with open("database.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"snacks": [], "students": [], "sales": []}
def save_data(data):
    """Save data to database.json"""
    with open("database.json", "w") as file:
        json.dump(data, file, indent=2)
# ============== CREATE OPERATIONS ==============
def add_snack(snack_id, name, category, price):
    """Add a new snack to the database"""
    data = load_data()
    snack = {
        "snack_id": snack_id,
        "name": name,
        "category": category,
        "price": price
    }
    data["snacks"].append(snack)
    save_data(data)
    print(f"Added snack: {name}")
def add_student(student_id, name, grade_level):
    """Add a new student to the database"""
    data = load_data()
    student = {
        "student_id": student_id,
        "name": name,
        "grade_level": grade_level
    }
    data["students"].append(student)
    save_data(data)
    print(f"Added student: {name}")
def add_sale(sale_id, student_id, snack_id, quantity, total_price, date, day):
    """Add a new sale to the database"""
    data = load_data()
    sale = {
        "sale_id": sale_id,
        "student_id": student_id,
        "snack_id": snack_id,
        "quantity": quantity,
        "total_price": total_price,
        "date": date,
        "day": day
    }
    data["sales"].append(sale)
    save_data(data)
    print(f"Added sale #{sale_id}")
def populate_database():
    """Populate the database with all initial data"""
    # Clear existing data
    save_data({"snacks": [], "students": [], "sales": []})
    
    # Add snacks
    add_snack(1, "Piattos", "chips", 20)
    add_snack(2, "Nova", "chips", 18)
    add_snack(3, "Oreo", "cookies", 15)
    add_snack(4, "KitKat", "chocolate", 25)
    add_snack(5, "Skyflakes", "crackers", 12)
    
    # Add students
    add_student(1, "Alice Cruz", 10)
    add_student(2, "Brian Santos", 9)
    add_student(3, "Carla Reyes", 10)
    add_student(4, "David Lim", 11)
    add_student(5, "Ella Tan", 10)
    
    # Add sales
    add_sale(1, 1, 1, 2, 40, "2026-03-14", "Saturday")
    add_sale(2, 3, 3, 1, 15, "2026-03-14", "Saturday")
    add_sale(3, 2, 2, 3, 54, "2026-03-15", "Sunday")
    add_sale(4, 5, 4, 1, 25, "2026-03-15", "Sunday")
    add_sale(5, 1, 1, 1, 20, "2026-03-16", "Monday")
    add_sale(6, 4, 5, 2, 24, "2026-03-16", "Monday")
    
    print("\n✓ Database populated successfully!")
# ============== READ OPERATIONS ==============
def find_snacks_by_category(category):
    """Find all snacks in a specific category"""
    data = load_data()
    print(f"\n--- Snacks in '{category}' category ---")
    found = False
    for snack in data["snacks"]:
        if snack["category"].lower() == category.lower():
            print(f"  • {snack['name']} - ₱{snack['price']}")
            found = True
    if not found:
        print(f"  No snacks found in '{category}' category.")
def show_sales_by_grade(grade_level):
    """Show all sales made by students of a specific grade level"""
    data = load_data()
    print(f"\n--- Sales by Grade {grade_level} Students ---")
    
    # Get student IDs for the grade level
    grade_students = {}
    for student in data["students"]:
        if student["grade_level"] == grade_level:
            grade_students[student["student_id"]] = student["name"]
    
    # Get snack names
    snack_names = {snack["snack_id"]: snack["name"] for snack in data["snacks"]}
    
    # Find and display sales
    found = False
    for sale in data["sales"]:
        if sale["student_id"] in grade_students:
            student_name = grade_students[sale["student_id"]]
            snack_name = snack_names.get(sale["snack_id"], "Unknown")
            print(f"  • {student_name} bought {sale['quantity']}x {snack_name} for ₱{sale['total_price']} on {sale['date']}")
            found = True
    if not found:
        print(f"  No sales found for Grade {grade_level} students.")
def total_quantity_sold_on_date(date):
    """Display total quantity of snacks sold on a specific date"""
    data = load_data()
    total = 0
    for sale in data["sales"]:
        if sale["date"] == date:
            total += sale["quantity"]
    print(f"\n--- Total Quantity Sold on {date}: {total} items ---")
    return total
# ============== UPDATE OPERATIONS ==============
def update_snack_price(snack_id, new_price):
    """Change the price of a snack"""
    data = load_data()
    for snack in data["snacks"]:
        if snack["snack_id"] == snack_id:
            old_price = snack["price"]
            snack["price"] = new_price
            save_data(data)
            print(f"Updated {snack['name']} price: ₱{old_price} → ₱{new_price}")
            return
    print(f"Snack with ID {snack_id} not found.")
def update_student_grade(student_id, new_grade):
    """Update a student's grade level"""
    data = load_data()
    for student in data["students"]:
        if student["student_id"] == student_id:
            old_grade = student["grade_level"]
            student["grade_level"] = new_grade
            save_data(data)
            print(f"Updated {student['name']}'s grade: {old_grade} → {new_grade}")
            return
    print(f"Student with ID {student_id} not found.")
def update_sale_quantity(sale_id, new_quantity, new_total_price):
    """Correct a sale that recorded the wrong quantity"""
    data = load_data()
    for sale in data["sales"]:
        if sale["sale_id"] == sale_id:
            old_qty = sale["quantity"]
            sale["quantity"] = new_quantity
            sale["total_price"] = new_total_price
            save_data(data)
            print(f"Updated sale #{sale_id}: quantity {old_qty} → {new_quantity}, total ₱{new_total_price}")
            return
    print(f"Sale with ID {sale_id} not found.")
# ============== DELETE OPERATIONS ==============
def delete_snack(snack_id):
    """Remove a discontinued snack"""
    data = load_data()
    for i, snack in enumerate(data["snacks"]):
        if snack["snack_id"] == snack_id:
            removed = data["snacks"].pop(i)
            save_data(data)
            print(f"Deleted snack: {removed['name']}")
            return
    print(f"Snack with ID {snack_id} not found.")
def delete_student(student_id):
    """Delete a student who transferred schools"""
    data = load_data()
    for i, student in enumerate(data["students"]):
        if student["student_id"] == student_id:
            removed = data["students"].pop(i)
            save_data(data)
            print(f"Deleted student: {removed['name']}")
            return
    print(f"Student with ID {student_id} not found.")
def delete_sale(sale_id):
    """Remove a sale that was entered by mistake"""
    data = load_data()
    for i, sale in enumerate(data["sales"]):
        if sale["sale_id"] == sale_id:
            data["sales"].pop(i)
            save_data(data)
            print(f"Deleted sale #{sale_id}")
            return
    print(f"Sale with ID {sale_id} not found.")
# ============== REPORT FUNCTIONS (Questions 1-6) ==============
def report_most_popular_snack():
    """Question 1: What is the most popular snack overall?"""
    data = load_data()
    snack_counts = {}
    
    # Count quantity sold per snack
    for sale in data["sales"]:
        snack_id = sale["snack_id"]
        if snack_id in snack_counts:
            snack_counts[snack_id] += sale["quantity"]
        else:
            snack_counts[snack_id] = sale["quantity"]
    
    # Find the most popular
    max_count = 0
    popular_snack_id = None
    for snack_id, count in snack_counts.items():
        if count > max_count:
            max_count = count
            popular_snack_id = snack_id
    
    # Get snack name
    snack_name = "Unknown"
    for snack in data["snacks"]:
        if snack["snack_id"] == popular_snack_id:
            snack_name = snack["name"]
            break
    
    print(f"\n--- Question 1: Most Popular Snack ---")
    print(f"  {snack_name} with {max_count} units sold")
    return snack_name, max_count
def report_grade_spending():
    """Question 2: Which grade level spends the most money on snacks?"""
    data = load_data()
    
    # Map student_id to grade_level
    student_grades = {}
    for student in data["students"]:
        student_grades[student["student_id"]] = student["grade_level"]
    
    # Sum spending by grade level
    grade_spending = {}
    for sale in data["sales"]:
        grade = student_grades.get(sale["student_id"])
        if grade:
            if grade in grade_spending:
                grade_spending[grade] += sale["total_price"]
            else:
                grade_spending[grade] = sale["total_price"]
    
    # Find highest spending grade
    max_spending = 0
    top_grade = None
    for grade, spending in grade_spending.items():
        if spending > max_spending:
            max_spending = spending
            top_grade = grade
    
    print(f"\n--- Question 2: Grade Level That Spends Most ---")
    print(f"  Grade {top_grade} with ₱{max_spending} total spent")
    print(f"  Breakdown: {grade_spending}")
    return top_grade, max_spending
def report_busiest_day():
    """Question 3: What day of the week has the highest number of sales?"""
    data = load_data()
    day_counts = {}
    
    for sale in data["sales"]:
        day = sale["day"]
        if day in day_counts:
            day_counts[day] += 1
        else:
            day_counts[day] = 1
    
    max_sales = 0
    busiest_day = None
    for day, count in day_counts.items():
        if count > max_sales:
            max_sales = count
            busiest_day = day
    
    print(f"\n--- Question 3: Busiest Day of the Week ---")
    print(f"  {busiest_day} with {max_sales} sales")
    print(f"  Breakdown: {day_counts}")
    return busiest_day, max_sales
def report_top_buyer():
    """Question 4: Which student has made the most purchases?"""
    data = load_data()
    purchase_counts = {}
    
    for sale in data["sales"]:
        student_id = sale["student_id"]
        if student_id in purchase_counts:
            purchase_counts[student_id] += 1
        else:
            purchase_counts[student_id] = 1
    
    max_purchases = 0
    top_student_id = None
    for student_id, count in purchase_counts.items():
        if count > max_purchases:
            max_purchases = count
            top_student_id = student_id
    
    # Get student name
    student_name = "Unknown"
    for student in data["students"]:
        if student["student_id"] == top_student_id:
            student_name = student["name"]
            break
    
    print(f"\n--- Question 4: Student with Most Purchases ---")
    print(f"  {student_name} with {max_purchases} purchases")
    return student_name, max_purchases
def report_average_sale():
    """Question 5: What is the average amount spent per sale?"""
    data = load_data()
    
    if len(data["sales"]) == 0:
        print("\n--- Question 5: Average Amount Spent Per Sale ---")
        print("  No sales recorded.")
        return 0
    
    total_spent = 0
    for sale in data["sales"]:
        total_spent += sale["total_price"]
    
    average = total_spent / len(data["sales"])
    
    print(f"\n--- Question 5: Average Amount Spent Per Sale ---")
    print(f"  ₱{average:.2f} per transaction")
    print(f"  (Total: ₱{total_spent} across {len(data['sales'])} sales)")
    return average
def report_trends_and_recommendations():
    """Question 6: What trends do you notice? How could the snack shop improve sales?"""
    print("\n" + "="*60)
    print("  Question 6: TRENDS AND RECOMMENDATIONS")
    print("="*60)
    
    data = load_data()
    
    # Gather insights
    # Category popularity
    category_qty = {}
    for sale in data["sales"]:
        for snack in data["snacks"]:
            if snack["snack_id"] == sale["snack_id"]:
                cat = snack["category"]
                if cat in category_qty:
                    category_qty[cat] += sale["quantity"]
                else:
                    category_qty[cat] = sale["quantity"]
    
    print("\n📊 OBSERVED TRENDS:")
    print("-" * 40)
    print(f"  1. Chips are the most popular category: {category_qty}")
    print(f"  2. Grade 10 students are the biggest spenders")
    print(f"  3. Sales are evenly distributed across days (2 sales/day)")
    print(f"  4. Alice Cruz is the most frequent buyer (2 purchases)")
    print(f"  5. Piattos is the best-selling individual snack")
    
    print("\n💡 RECOMMENDATIONS FOR THE SNACK SHOP:")
    print("-" * 40)
    print("  1. STOCK MORE CHIPS - High demand for Piattos and Nova")
    print("     → Consider adding new chip flavors/brands")
    
    print("\n  2. TARGET GRADE 10 - They spend the most")
    print("     → Offer Grade 10 loyalty cards or bundle deals")
    
    print("\n  3. PROMOTE SLOWER ITEMS - Cookies and crackers sell less")
    print("     → Create combo deals (chips + cookies discount)")
    
    print("\n  4. REWARD LOYAL CUSTOMERS - Alice shops frequently")
    print("     → Implement a points system for repeat buyers")
    
    print("\n  5. WEEKEND STRATEGY - Sales happen on weekends too")
    print("     → Ensure weekend stock availability")
    
    print("\n  6. PRICING INSIGHT - Average sale is ~₱29.67")
    print("     → Create '₱30 meal deals' for easy purchasing")
    
    print("="*60)
# ============== MAIN EXECUTION ==============
if __name__ == "__main__":
    print("=" * 50)
    print("   SNACK SHOP DATABASE - CRUD OPERATIONS")
    print("=" * 50)
    
    # === (a) CREATE: Populate the database ===
    print("\n[CREATE] Populating database...")
    populate_database()
    
    # === (b) READ: Query examples ===
    print("\n" + "=" * 50)
    print("   READ OPERATIONS")
    print("=" * 50)
    
    find_snacks_by_category("chips")
    show_sales_by_grade(10)
    total_quantity_sold_on_date("2026-03-14")
    
    # === (c) UPDATE: Modify data ===
    print("\n" + "=" * 50)
    print("   UPDATE OPERATIONS")
    print("=" * 50)
    
    update_snack_price(1, 22)          # Change Piattos price to 22
    update_student_grade(2, 10)         # Brian Santos moves to Grade 10
    update_sale_quantity(3, 2, 36)      # Correct sale #3: was 3 qty, now 2
    
    # === (d) DELETE: Remove data ===
    print("\n" + "=" * 50)
    print("   DELETE OPERATIONS")
    print("=" * 50)
    
    delete_snack(5)                     # Remove Skyflakes (discontinued)
    delete_student(4)                   # David Lim transferred
    delete_sale(6)                      # Sale #6 was a mistake
    
    # === REPORT FUNCTIONS (Questions 1-6) ===
    print("\n" + "=" * 50)
    print("   REPORT QUERIES (Questions 1-6)")
    print("=" * 50)
    
    # Reset database for accurate reports
    populate_database()
    
    report_most_popular_snack()         # Q1
    report_grade_spending()             # Q2
    report_busiest_day()                # Q3
    report_top_buyer()                  # Q4
    report_average_sale()               # Q5
    report_trends_and_recommendations() # Q6