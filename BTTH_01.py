inventory_stock = 100
total_revenue = 0.0

def calculate_final_price(quantity, price):
    subtotal   = quantity*price
    discount = 0
    if subtotal  >= 1000:
        discount = subtotal*0.1
    after_discount = subtotal - discount
    vat = after_discount*0.08
    final_total = after_discount + vat
    return subtotal, discount, vat, final_total

def add_stock():
    global inventory_stock
    while True:
        print("--- NHẬP HÀNG ---")
        new_quantity = input("Nhập số lượng sản phẩm muốn thêm: ")
        if new_quantity.isdigit():
            new_quantity = int(new_quantity)
            if new_quantity == 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
            print(f"Đã nhập thành công {new_quantity} sản phẩm")
            inventory_stock += new_quantity
            print(f"Tồn kho hiện tại: {inventory_stock}")
            break
        else:
            print("Dữ liệu nhập vào phải lớn hơn 0.")

def process_sale():
    global inventory_stock, total_revenue
    print("--- BÁN HÀNG ---")
    new_quantity = input("Hãy nhập số lượng cần mua: ")
    if new_quantity.isdigit():
        new_quantity = int(new_quantity)
        if new_quantity == 0:
            print("Số lượng mua phải lớn hơn 0")
            return
        if new_quantity > inventory_stock:
            print("Không đủ số lượng cung cấp")
            return
    else:
        print("Dữ liệu không hợp lệ")
        return
    try:
        new_price = float(input("Hãy nhập giá sản phẩm: "))
        if new_price <= 0:
            print("Đơn giá phải lớn hơn 0")
            return
        subtotal, discount, vat, final_total = calculate_final_price(new_quantity, new_price)
        inventory_stock -= new_quantity
        total_revenue += final_total
        print(f'''
            -> Hóa đơn chi tiết:
            Số lượng: {new_quantity} | Đơn giá: ${new_price}
            Tạm tính: ${subtotal}
            Giảm giá (10%): {discount}
            Thuế VAT (8%): ${vat}
            Tổng thanh toán: ${final_total}
            Đã bán thành công!
            ''')
    except ValueError:
        print("Giá sản phẩm phải là số thập phân")
        return

def print_report():
    """
    Hiển thị báo cáo tổng quan của cửa hàng.

    Chức năng:
    - Hiển thị số lượng sản phẩm còn trong kho.
    - Hiển thị tổng doanh thu đã bán được.
    - Sử dụng dữ liệu từ các biến toàn cục inventory_stock
      và total_revenue.
    """

    print("\n--- BÁO CÁO TỔNG QUAN ---")
    print(f"Tồn kho hiện tại: {inventory_stock}")
    print(f"Tổng doanh thu: ${total_revenue:.2f}")
    
def main():
    while True:
        choice = input("""
                ========== TECHSTORE MANAGEMENT SYSTEM ==========
                1. Nhập thêm hàng vào kho
                2. Bán hàng (Tính toán hóa đơn)
                3. Xem báo cáo tổng quan
                4. Thoát chương trình
                =================================================
                Chọn chức năng (1-4): """)
        if choice.isdigit():
            choice = int(choice)
            match choice:
                case 1:
                    add_stock()
                case 2:
                    process_sale()
                case 3:
                    print_report()
                case 4:
                    print("Thoát chương trình")
                    break
                case _:
                    print("Chỉ được chọn từ 1-4")
        else:
            print("Hãy nhập số tự nhiên")

main()