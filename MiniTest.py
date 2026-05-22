unit_price = input("Nhập đơn giá của một sản phẩm: ")
quantity = input("Nhập số lượng mua sản phẩm")

total_amount = {unit_price} * {quantity}

if total_amount >= 1000000:
    total_amount * 0.1
    
if total_amount < 1000000:
    print("Không giảm giá!")

password = int(input("Nhập mật khẩu: "))

while True:
    print("")
    if password in