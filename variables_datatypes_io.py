
print("HCL GUVI - Shopping Bill Calculator")

product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))

total = price * quantity
discount_amount = total * discount / 100
final_amount = total - discount_amount

print("\n--- Shopping Bill ---")
print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Original Amount:", total)
print("Discount:", discount_amount)
print("Final Amount:", round(final_amount, 2))

print("\n--- Data Types ---")
print(type(product))
print(type(price))
print(type(quantity))
print(type(discount))