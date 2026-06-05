available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_ticket_price(ticket_count, ticket_class):
    """
    Tinh toan tong chi phi dat ve dua tren so luong va hang ghe.
    Args:
        ticket_count (int): So luong ve muon mua.
        ticket_class (int): Hang ve (1: Economy, 2: Business).
    Returns:
        float: Tong so tien cuoi cung phai thanh toan sau khi tinh phi dich vu.
    """
    if ticket_class == 1:
        price_per_ticket = BASE_PRICE
    else:
        price_per_ticket = BASE_PRICE * 1.5
        
    subtotal = ticket_count * price_per_ticket
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee
    
    print("-> Xác nhận đặt chỗ:")
    if ticket_class == 1:
        print(f"Số lượng: {ticket_count} | Hạng: Economy")
    else:
        print(f"Số lượng: {ticket_count} | Hạng: Business")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")
    
    return final_total

def process_booking(ticket_count, final_total):
    global available_seats, flight_revenue
    if ticket_count > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
    else:
        available_seats -= ticket_count
        flight_revenue += final_total
        print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

def process_refund(ticket_count):
    global available_seats, flight_revenue
    if available_seats + ticket_count > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0
    else:
        refund_amount = ticket_count * BASE_PRICE * 0.8
        available_seats += ticket_count
        flight_revenue -= refund_amount
        return refund_amount

def print_flight_report():
    """
    In ra bao cao tinh trang cho ngoi va doanh thu hien tai cua chuyen bay VN2026.
    """
    booked_seats = 50 - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")
            try:
                ticket_count = int(input("Nhập số lượng vé: "))
                if ticket_count <= 0:
                    print("Số lượng vé nhập vào phải lớn hơn 0.")
                    continue
                    
                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if ticket_class != 1 and ticket_class != 2:
                    print("Hạng vé không hợp lệ. Vui lòng chọn 1 hoặc 2.")
                    continue
                
                final_total = calculate_ticket_price(ticket_count, ticket_class)
                process_booking(ticket_count, final_total)
            except ValueError:
                print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ.")
                
        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                ticket_count = int(input("Nhập số lượng vé muốn hủy: "))
                if ticket_count <= 0:
                    print("Số lượng vé nhập vào phải lớn hơn 0.")
                    continue
                    
                total_refund = process_refund(ticket_count)
                if total_refund > 0.0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${total_refund:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
            except ValueError:
                print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ.")
                
        elif choice == "3":
            print_flight_report()
            
        elif choice == "4":
            print("Hệ thống đang đóng. Cảm ơn và tạm biệt!")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 4.")

main()