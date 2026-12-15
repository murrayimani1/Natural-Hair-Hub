product = input('Enter product name: ')
price = float(input('Enter product price: '))
product_type = input('Enter product type: ')

# Determine price category
if price < 10:
    price_category = "Budget"
elif 10 <= price <= 24.99:
    price_category = "Mid-range"
else:
    price_category = "Premium"

# Display product information
print(f"Product: {product}")
print(f"Price: ${price:.2f}")
print(f"Type: {product_type}")
print(f"Price Category: {price_category}")