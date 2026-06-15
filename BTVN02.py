"""
(1) PHÂN TÍCH LỖI (CODE REVIEW) - RIKKEI COFFEE SYSTEM
1. Hậu quả của public 'points':
   - Làm mất tính toàn vẹn dữ liệu (Data Integrity). Hệ thống bị sai lệch toán học 
     (ví dụ: điểm âm) hoặc crash (TypeError) khi cộng/trừ điểm với dữ liệu chuỗi.

2. Decorator tạo "bộ lọc" kiểm tra dữ liệu:
   - Sử dụng `@property` (để đọc) kết hợp với `@<attribute_name>.setter` (để ghi). 
     Cụ thể ở đây là `@points.setter`.

3. Lý do truyền 'self' vào 'is_eligible_for_voucher' là thiết kế tồi:
   - Hàm hoàn toàn không truy cập hay thay đổi trạng thái của đối tượng (không dùng 
     bất kỳ thuộc tính nào qua `self`). Việc ép truyền `self` buộc hệ thống phải 
     khởi tạo một object "ảo" không cần thiết, gây lãng phí bộ nhớ và bất tiện.

4. Decorator chuyển thành hàm tiện ích và phân biệt với @classmethod:
   - Cần dùng Decorator `@staticmethod`.
   - Phân biệt:
     + @staticmethod: Không nhận tham số mặc định nào (`self` hay `cls`), hoạt động 
       như một hàm độc lập được gom nhóm vào Class logic.
     + @classmethod: Nhận tham số đầu tiên là chính Class đó (`cls`), thường dùng 
       để tạo các Factory Method hoặc truy cập Class Variable.
"""

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Khởi tạo thuộc tính ẩn danh (Name Mangling)
        self.__points = 0  
        
        # Gọi setter để kiểm duyệt dữ liệu ngay khi khởi tạo ban đầu
        self.points = points 

    # --- ĐÓNG GÓI THUỘC TÍNH POINTS ---
    @property
    def points(self):
        """Getter: Trả về số điểm tích lũy hiện tại."""
        return self.__points

    @points.setter
    def points(self, value):
        """Setter: Bộ lọc kiểm duyệt dữ liệu đầu vào."""
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            return  # Từ chối thay đổi, giữ nguyên giá trị cũ
        self.__points = value

    def add_points(self, amount):
        """Cộng thêm điểm sau khi mua hàng (có kiểm tra tính hợp lệ)."""
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng thêm không hợp lệ!")

    # --- THIẾT KẾ LẠI TIỆN ÍCH KHUYẾN MÃI ---
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        """Static Method: Kiểm tra điều kiện hóa đơn độc lập, không cần tạo object."""
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM THỬ HỆ THỐNG SAU KHI SỬA LỖI ---

print("--- 1. Khởi tạo thẻ thành viên hợp lệ ---")
card1 = MemberCard("Le Van C", 100)
print(f"Khách hàng: {card1.customer_name} | Điểm khởi tạo: {card1.points}\n")

print("--- 2. Thử nghiệm kịch bản thu ngân nhập sai dữ liệu ---")
# Thử gán điểm âm
print("[Thử gán điểm -50]")
card1.points = -50 
print(f"-> Điểm hiện tại sau khi gán lỗi: {card1.points} (Hệ thống đã giữ nguyên)\n")

# Thử gán chuỗi chữ
print("[Thử gán điểm \"một trăm\"]")
card1.points = "một trăm"
print(f"-> Điểm hiện tại sau khi gán lỗi: {card1.points} (Hệ thống không bị crash)\n")

print("--- 3. Thử nghiệm hàm tiện ích Voucher trực tiếp từ Class ---")
# Gọi trực tiếp từ Class MemberCard mà không cần qua object card1
bill = 250000
result = MemberCard.is_eligible_for_voucher(bill)
print(f"Hóa đơn {bill:,} VNĐ có được tặng Voucher không? -> {result}")