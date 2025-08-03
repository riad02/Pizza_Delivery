print("Welcome to Pizza Mama!")
size = input("What size pizza do you want? Small, Medium, Large:\n")
pepperoni = input("Do you want pepperoni on your pizza? Y for Yes and N for No\n")
extra_cheese = input("Do you want extra cheese? Y for Yes and N for No\n")

bill = 0
receipt = "\n------ Pizza Mama Receipt ------\n"

# Pizza size pricing
if size == "Small":
    bill += 400
    receipt += "Pizza Size: Small - 400 Taka\n"
elif size == "Medium":
    bill += 800
    receipt += "Pizza Size: Medium - 800 Taka\n"
elif size == "Large":
    bill += 1500
    receipt += "Pizza Size: Large - 1500 Taka\n"
else:
    receipt += "Invalid pizza size selected.\n"

# Pepperoni pricing
if pepperoni == "Y":
    if size == "Small":
        bill += 200
        receipt += "Pepperoni Added - 200 Taka\n"
    elif size in ["Medium", "Large"]:
        bill += 300
        receipt += "Pepperoni Added - 300 Taka\n"

# Extra cheese pricing
if extra_cheese == "Y":
    bill += 100
    receipt += "Extra Cheese Added - 100 Taka\n"

# Final total
receipt += "-------------------------------\n"
receipt += f"Total: {bill} Taka\n"
receipt += "Thank you for ordering at Pizza Mama! 🍕"

print(receipt)
