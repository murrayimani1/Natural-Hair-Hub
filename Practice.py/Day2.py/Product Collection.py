products = [
    {
        'name': 'Mousse Def Texture Foam',
        'brand': 'The Doux',
        'price': '$17.99',
        'type': 'Styling Foam'
    },
    {
        'name': 'Curl Maker',
        'brand': 'Camille Rose',
        'price': '$22.00',
        'type': 'Curl Defining Gel'
    },
    {
        'name': 'Styling Cream',
        'brand': 'Pattern',
        'price': '$29.00',
        'type': 'Styling Cream'
    }
]

def display_product(product):
    print(f"Product Name: {product['name']}")
    print(f"Brand: {product['brand']}")
    print(f"Price: {product['price']}")
    print(f"Type: {product['type']}")

display_product(products[0])

for product in products:
    display_product(product)