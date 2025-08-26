from datetime import datetime as dt

def logger(func):
    def wrapper(*args, **kwargs):
        with open('log.txt', 'a') as log_file:
            running_log = f"[{dt.now()}] Executed '{func.__name__}'...\n"
            log_file.write(running_log)
        result = func(*args, **kwargs)
        return result
    return wrapper


class Order:
    orders = []
    discount_rate = 0

    @logger
    def add_item_by_id(self, product_id, quantity):
        with open("product.csv", "r") as file:
            lines = file.readlines()[1:] 
            for line in lines:
                fields = line.strip().split(",")  
                if fields[0] == product_id:
                    price = float(fields[2])
                    total = price * quantity
                    self.orders.append({
                        "product_id": product_id,
                        "name": fields[1].strip(),
                        "price": price,
                        "quantity": quantity,
                        "total": total
                    })
                    with open("log.txt", "a") as log:
                        log.write(f"[{dt.now()}] Added item: {fields[1]} (x{quantity}) - Total: {total}\n")
                    return
        with open("log.txt", "a") as log:
            log.write(f"[{dt.now()}] Invalid product ID attempt: {product_id}\n")

    @classmethod
    @logger
    def set_discount(cls, discount_rate):
        cls.discount_rate = discount_rate
        with open('log.txt', 'a') as log_file:
            log_file.write(f"[{dt.now()}] Discount set to {discount_rate}%\n")

    @staticmethod
    def is_valid_product_id(product_id):
        with open("product.csv", "r") as file:
            lines = file.readlines()[1:]
            for line in lines:
                fields = line.strip().split(",")
                if fields[0] == product_id:
                    return True
        with open("log.txt", "a") as log_file:
            log_file.write(f"[{dt.now()}] Invalid product ID attempt: {product_id}\n")
        return False

    @logger
    def print_invoice(self):
        print("\n" + "="*40)
        print("        PYTHON E-COMMERCE INVOICE       ")
        print("="*40)
        print(f"{'Product':15}{'Qty':<5}{'Price':<10}{'Total'}")
        print("-"*40)

        subtotal = 0
        for item in self.orders:
            subtotal += item["total"]
            print(f"{item['name']:15}{item['quantity']:<5}{item['price']:<10}{item['total']}")

        print("-"*40)
        print(f"{'Subtotal:':30}{subtotal}")
        if Order.discount_rate > 0:
            discount_amount = subtotal * Order.discount_rate / 100
            final_total = subtotal - discount_amount
            print(f"Discount ({Order.discount_rate}%):".ljust(30) + f"-{discount_amount}")
            print(f"{'Final Total:':30}{final_total}")
        else:
            print(f"{'Final Total:':30}{subtotal}")
        print("="*40 + "\n")



order = Order()
order.add_item_by_id("1", 2) 
order.add_item_by_id("4", 3)   
order.add_item_by_id("3", 1)   
Order.set_discount(10)

order.print_invoice()
