'''
An E-Commerce Company wants to validate
order processing
The system should accept:
1.product stock
2.payment address
3.delivery address
raise exception if:
1.stock unavailable
2.payment failed
3.address is empty
if all validation pass:
print("Order Successfully placed")
'''
class StockUnavailableError(Exception):
    def __init__(self, message):
        self.message = message
class PaymentFailedError(Exception):
    def __init__(self, message):
        self.message = message
class AddressEmptyError(Exception):
    def __init__(self, message):
        self.message = message
def process_order(stock, payment_status, delivery_address):
    try:
        if stock <= 0:
            raise StockUnavailableError("Stock Unavailable")
        if payment_status.lower() != "success":
            raise PaymentFailedError("Payment Failed")
        if delivery_address.strip() == "":
            raise AddressEmptyError("Address is Empty")
        print("Order Successfully Placed")
    except StockUnavailableError as e:
        print("Error:", e.message)
    except PaymentFailedError as e:
        print("Error:", e.message)
    except AddressEmptyError as e:
        print("Error:", e.message)
stock = int(input("Enter Product Stock: "))
payment_status = input("Enter Payment Status (success/failed): ")
delivery_address = input("Enter Delivery Address: ")
process_order(stock, payment_status, delivery_address)