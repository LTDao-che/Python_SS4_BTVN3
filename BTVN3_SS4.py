bill_amount = int(input("Nhập số Lượng hóa đơn trong ca: "))

max_bill = 0
min_bill = 0

for i in range(1, bill_amount + 1):
    price = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if i == 1:
        max_bill = price
        min_bill = price
    else:
       
       if price > max_bill:
            max_bill = price

       if price < min_bill:
            min_bill = price
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", max_bill, "VND")
print("Hóa đơn có giá trị thấp nhất:", min_bill, "VND")