total = 0
item = []

while True:
    item_name = input("Enter your Item or (done or finish):> ")
    if item_name.lower() == "done" or item_name.lower() == "finish":
        break

    price = float(input(f"Enter price for {item_name}:> "))
    quantity = int(input(f"Enter quantity for {item_name}:> "))

    item.append(
        {
            "name": item_name,
            "price": price,
            "quantity": quantity,
            "subtotal": price * quantity,
        }
    )

    total += price * quantity


# Apply discounts
if total > 100:
    discount = total * 0.1
    total -= discount
    print(f"Discount applied: ${discount:.2f}")


# Display receipt
print("\n--- RECEIPT ---")

for i in item:
    print(f"{i['name']} x{i['quantity']}: ${i['subtotal']:.2f}")

print(f"Total: ${total:.2f}")
