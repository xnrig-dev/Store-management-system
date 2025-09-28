import json
from datetime import datetime

class SimpleECommerce:
    def __init__(self):
        self.users = {}
        self.products = {
            1: {"name": "Laptop", "price": 999.99, "stock": 5},
            2: {"name": "Smartphone", "price": 699.99, "stock": 8},
            3: {"name": "Headphones", "price": 149.99, "stock": 12},
            4: {"name": "Book", "price": 29.99, "stock": 20}
        }
        self.cart = {}
        self.current_user = None
    
    def register(self, username, password):
        if username in self.users:
            return False, "Username exists!"
        self.users[username] = password
        return True, "Registered successfully!"
    
    def login(self, username, password):
        if username in self.users and self.users[username] == password:
            self.current_user = username
            return True, f"Welcome {username}!"
        return False, "Invalid login!"
    
    def logout(self):
        self.current_user = None
        return "Logged out!"
    
    def show_products(self):
        print("\n=== PRODUCTS ===")
        for id, product in self.products.items():
            print(f"{id}. {product['name']} - ${product['price']} (Stock: {product['stock']})")
    
    def add_to_cart(self, product_id, quantity=1):
        if product_id not in self.products:
            return "Product not found!"
        
        if self.products[product_id]['stock'] < quantity:
            return f"Only {self.products[product_id]['stock']} available!"
        
        if product_id in self.cart:
            self.cart[product_id] += quantity
        else:
            self.cart[product_id] = quantity
        
        return f"Added {quantity} {self.products[product_id]['name']} to cart!"
    
    def view_cart(self):
        if not self.cart:
            return "Cart is empty!"
        
        print("\n=== YOUR CART ===")
        total = 0
        for product_id, quantity in self.cart.items():
            product = self.products[product_id]
            item_total = product['price'] * quantity
            print(f"{product['name']} x {quantity} = ${item_total:.2f}")
            total += item_total
        print(f"TOTAL: ${total:.2f}")
        return total
    
    def checkout(self):
        if not self.cart:
            return "Cart is empty!"
        
        # Check stock
        for product_id, quantity in self.cart.items():
            if self.products[product_id]['stock'] < quantity:
                return f"Not enough stock for {self.products[product_id]['name']}!"
        
        # Process order
        total = self.view_cart()
        order_id = datetime.now().strftime("%Y%m%d%H%M%S")
        
        # Update stock
        for product_id, quantity in self.cart.items():
            self.products[product_id]['stock'] -= quantity
        
        self.cart = {}
        return f"Order #{order_id} completed! Total: ${total:.2f}"

# Let's test it right here!
def demo():
    shop = SimpleECommerce()
    
    print("🚀 WELCOME TO SIMPLE E-COMMERCE DEMO!")
    print("=" * 40)
    
    # Show products
    shop.show_products()
    
    # Register and login
    print("\n" + "="*40)
    print("👤 REGISTERING USER...")
    result, msg = shop.register("alice", "pass123")
    print(msg)
    
    print("\n🔐 LOGGING IN...")
    result, msg = shop.login("alice", "pass123")
    print(msg)
    
    # Add items to cart
    print("\n" + "="*40)
    print("🛒 SHOPPING...")
    print(shop.add_to_cart(1, 1))  # Laptop
    print(shop.add_to_cart(3, 2))  # Headphones
    
    # View cart
    print("\n" + "="*40)
    print("📋 VIEWING CART...")
    shop.view_cart()
    
    # Checkout
    print("\n" + "="*40)
    print("💰 CHECKOUT...")
    print(shop.checkout())
    
    # Show updated stock
    print("\n" + "="*40)
    print("📦 UPDATED STOCK:")
    shop.show_products()

# Run the demo
demo()