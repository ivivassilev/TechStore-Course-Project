class TechStore:

    def __init__(self, store_name):
        self.store_name = store_name
        self.products = [] # Empty list for products

    # Add new product
    def add_product(self, product_name, price):
        # Dict for product
        new_product = {'name': product_name, 'price': price}
        # Add to the list
        self.products.append(new_product)
        print("Успешно добавихте " + product_name + " за " + str(price) + " лв.")

    def find_cheap_products(self, max_price):
        print("--- Търсим продукти до " + str(max_price) + " лв. в " + self.store_name + " ---")
        
        # Check the list with products
        for product in self.products:
            if product['price'] <= max_price:
                # If the condition is true then print
                print("Намерен евтин продукт: " + product['name'] + " - " + str(product['price']) + " лв.")