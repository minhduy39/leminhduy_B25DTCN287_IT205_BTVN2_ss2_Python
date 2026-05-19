# [BÁO CÁO SỬA LỖI LOGIC]:
# - Lỗi cũ: Dùng toán tử 'or' khiến hệ thống duyệt sai người thiếu tuổi/thiếu cân.
# - Giải pháp: Thay thế bằng toán tử 'and' để bắt buộc thỏa mãn đồng thời 2 điều kiện.
# - Sự khác biệt của and và or là and cần đúng cả 2 vế còn or thì chỉ cần đúng 1 trong 2 là trả về True
print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))


if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    

