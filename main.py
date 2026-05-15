from models import TechStore

my_store = TechStore("Техно Свят")

print("--- Зареждане на магазина ---")
my_store.add_product("Лаптоп", 1200.50)
my_store.add_product("Мишка", 45.00)
my_store.add_product("Клавиатура", 30.00)
my_store.add_product("Монитор", 350.00)

print("\n") # Print empty row


# Search products <=50 lv
my_store.find_cheap_products(50.00)