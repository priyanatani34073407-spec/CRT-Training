age = int(input("Enter age: "))
tickets = int(input("Enter number of tickets: "))

# Step 1: Check for invalid input
if age < 0 or tickets <= 0:
    print("Invalid")
else:
    # Step 2: Determine price per ticket based on age
    if age < 12:
        price = 100
    elif age >= 70:
        price = 200
    else:
        price = 150
        
    # Step 3: Calculate initial total cost
    total = price * tickets
    
    # Step 4: Apply a 10% discount if buying more than 5 tickets
    if tickets > 5:
        total = total - (total * 10 // 100)
        print("10% discount applied")

    # Step 5: Convert total to a whole number to remove .0 and print
    print("Price per ticket =", price)
    print("Total cost =", int(total))