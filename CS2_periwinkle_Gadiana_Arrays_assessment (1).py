products = []   
prices = []     

while True:
    print("\n=== INVENTORY MENU ===")
    print("1. Add Product")
    print("2. Show Products")
    print("3. Search Product")
    print("4. Update Price")
    print("5. Exit")

    choice = input("Choose an option: ")
                   
    if choice == "1":
        name = input("Enter product name: ")
        while True:
            try:
                price = float(input("Enter price: "))
                break
            except:
                print("Please enter a valid number.")
        products.append(name)
        prices.append(price)
        print("Product added!")

    
    elif choice == "2":
        if len(products) == 0:
            print("No products yet.")
        else:
            print("\n--- Product List ---")
            for i in range(len(products)):
                print(f"{i+1}. {products[i]} - ₱{prices[i]}")

    
    elif choice == "3":
        find = input("Enter product name to search: ")
        if find in products:
            idx = products.index(find)
            print(f"Found: {products[idx]} - ₱{prices[idx]}")
        else:
            print("Product not found.")

    
    elif choice == "4":
        find = input("Enter product name to update: ")
        if find in products:
            idx = products.index(find)
            while True:
                try:
                    new_price = float(input("Enter new price: "))
                    break
                except:
                    print("Invalid number. Try again.")
            prices[idx] = new_price
            print("Price updated!")
        else:
            print("Product not found.")


    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
