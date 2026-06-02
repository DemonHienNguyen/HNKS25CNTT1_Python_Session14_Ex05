""" 
    Phân tích và thiết kế giải pháp:
        + input: 
            + Quản lý menu ()  
            + In ra menu ()
            + Hàm hiển thị ra dánh sách(List)
            + Cập nhật điểm thi sinh viên (List)
            + Tìm sinh viên thủ khoa (List)
            + Báo cáo thống kê (List)
        + Output 
            + Danh sách
            + Thông báo
        + Đề xuất giải pháp:
            + dùng các hàm rồi lắp ghép lại với nhau 
            +  chạy bằng hàm main và chạy từng hàm với mỗi chức năng mà người dùng nhập
        + BẪY
            1. NẾU NGƯỜI DÙNG NHẬP MÃ HỌC VIÊN TRÙNG
            => THÔNG BÁO MÃ HỌC VIÊN ĐÃ TỒN TẠI => NHẬP MÃ KHÁC
            2. NẾU NGƯỜI DÙNG NHẬP ĐIỂM KHÔNG HỢP LỆ
            =>  VALIDATE BẮT LỖI VÀ THÔNG BÁO ĐIỂM KHÔNG HỢP LỆ
            3. DANH SÁCH TRỐNG !
            HỆ THỐNG  CHƯA CÓ DỮ LIỆU SINH VIÊN
        + MÔ TẢ LUỒNG XỬ LÝ 
            Chức năng 2:
                + TA SẼ ĐỂ NGƯỜI DÙNG NHẬP MÃ HỌC SINH MÀ TA MUỐN ĐỔI QUÀ
                + NẾU KHÔNG TÌM THẤY THÌ SẼ BÁO LỖI VÀ THOÁT KHỎI CHWUCS NĂNG ĐÓ
                + NẾU CÓ THÌ SẼ CHO NGƯỜI DÙNG NHẬP SỐ LƯỢNG ĐIỂM MÀ MUỐN ĐỔI
                + NẾU SỐ LƯỢNG ĐIỂM LỚN HƠN ĐIỂM HIỆN TẠI NGƯỜI DÙNG CÓ THÌ 
                => BÁO LỖI VÀ CHO NGƯỜI DÙNG  NHẬP LẠI
                => CÒN THỎA MÃN THÌ TRỪ VÀO ĐIỂM NGƯỜI DÙNG VÀ CÔNG VÀO ĐIỂM CHI TIÊU
                => THÔNG BÁO CHO NGƯỜI DÙNG ĐỔI QUÀ THÀNH CÔNG !
            + CHỨC NĂNG 5:
                + TA SẼ ĐỂ NGƯỜI DÙNG NHẬP MÃ HỌC SINH MÀ TA MUỐN TÍNH ĐIỂM
                + NẾU KHÔNG TÌM THẤY THÌ SẼ BÁO LỖI VÀ THOÁT KHỎI CHWUCS NĂNG ĐÓ
                + NẾU CÓ THÌ SẼ CHO NGƯỜI DÙNG NHẬP SỐ ĐIỂM GỐC MÀ TA ĐÃ ĐẠT ĐƯỢC
                => NẾU THỎA MÃN THÌ SẼ NHÂN VỚI HỆ SỐ GỐC RỒI CỘNG VÀO ĐIỂM CỦA NGƯỜI DÙNG
                => THOOGN BÁO ĐÃ THÊM SỐ LƯỢNG ĐIỂM THÀNH CÔNG 
                
"""

student_records = [
    
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

#  Hàm phụ
''' HÀM TÌM KIẾM THEO ID '''
def find_index (id_to_find, student_list):
    return next((i for i, value in enumerate(student_list) if (value["student_id"] == id_to_find)), -1)
'''Check có danh sách rỗng'''
def validate_student_list(student_list):
    if(not student_list):
        return True
    return False
def return_status(point):
    if(point < 500):
        return "Cần thích lũy thêm"
    elif(point <= 1500):
        return "Thành viên tiềm năng"
    return "Thành viên ưu tú"
''' HÀM HIỆN MENU '''
def show_menu():
    return int(input(
                "=== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY === \n"
                "1. Hiển thị sao kê điểm số \n"
                "2. Đổi điểm lấy phần thưởng \n"
                "3. Phúc khảo bài thi (Hoàn điểm) \n"
                "4. Kích hoạt (Hệ số nhân điểm)\n"
                "5. Chấm bài (Thêm điểm)\n"
                "6. Thoát chương trình \n"
                "=================================\n"
                "> Chọn chức năng (1 - 6): "
                ))
    
#  Hàm chính

''' HÀM IN RA DANH SÁCH HỌC VIÊN '''

def show_student_score(*args):
    if(validate_student_list(args)):
        print("Hệ thống chưa có dữ liệu sinh viên")
    else:
        print("="*111)
        print(" SAO KÊ ĐIỂM SỐ ".center(111, "-"))
        print(f"{"MÃ":<10}  | {"TÊN":<20} | {"HIỆN CÓ":<10} | {"ĐÃ TIÊU":<10} | {"HOÀN TRẢ":<10} | {"HỆ SỐ":<10} | {"TRẠNG THÁI":<20} |")
        print("-"*111)
        for student in args:
            status  = return_status(student["current_points"])
            print(f"[{student["student_id"] + "]":<10} | {student["name"]:<20} | {student["current_points"]:<10} | {student["spent_points"]:<10} | {student["refunded_points"]:<10} | x{student["multiplier"]:<10}| {status:<20} | ")
        print("-"*111)

    
    
''' HÀM ĐỔI QUÀ '''


def redeem_rewards(records):
    while True:
        id_wanna_to_trade = input("Vui lòng nhập mã sinh viên muốn đổi quà: ").strip().upper()
        if(not id_wanna_to_trade):
            print("Mã sinh viên không được để trống !")
            continue 
        break 
    result_index = find_index(id_wanna_to_trade, records)
    if(result_index == -1):
        print("Mã sinh viên không có trong mảng")
    else:
        print("="*74)
        while True:
            point_wanna_trade = int(input("Vui lòng nhập số điểm cần tiêu: "))
            if(point_wanna_trade <= 0):
                print("số lượng điểm không được âm !")
                continue 
            if(point_wanna_trade > records[result_index]["current_points"]):
                print("số điểm quá mức so với mức hiện tại !")
                continue 
            break 
        records[result_index]["current_points"] -= point_wanna_trade
        records[result_index]["spent_points"] += point_wanna_trade
        print()
        print(f">> Giao dịch thành công ! '{records[result_index]["name"]}' đã tiêu {point_wanna_trade}. số dư còn lại {records[result_index]["current_points"]} !")

'''HÀM HOÀN TRẢ ĐIỂM'''
def appeal_score(records):
    while True:
        id_wanna_to_trade = input("Vui lòng nhập mã sinh viên cần phúc khảo: ").strip().upper()
        if(not id_wanna_to_trade):
            print("Mã sinh viên không được để trống !")
            continue 
        break 
    result_index = find_index(id_wanna_to_trade, records)
    if(result_index == -1):
        print("Mã sinh viên không có trong mảng")
    else:
        print("="*74)
        while True:
            point_wanna_trade = int(input("Vui lòng nhập số điểm cần được hoàn lại: "))
            if(point_wanna_trade <= 0):
                print("số lượng điểm không được âm !")
                continue 
            if(point_wanna_trade > records[result_index]["spent_points"]):
                print("số điểm quá mức so với mức điêm tiêu !")
                continue 
            break 
        records[result_index]["spent_points"] -= point_wanna_trade
        records[result_index]["refunded_points"] += point_wanna_trade
        records[result_index]["current_points"] += point_wanna_trade
        print()
        print(f">> Hoàn điểm thành công ! '{records[result_index]["name"]}' được cộng lại {point_wanna_trade} !")
'''HÀM ĐỂ KÍCH HOẠT HỆ SỐ NHÂN TRONG DỊP LỄ'''
def activate_multiplier(records):
    while True:
        id_wanna_to_up = input("Vui lòng nhập mã học viên nhận hệ số: ").strip().upper()
        if(not id_wanna_to_up):
            print("Mã sinh viên không được để trống !")
            continue 
        break 
    result_index = find_index(id_wanna_to_up, records)
    if(result_index == -1):
        print("Mã sinh viên không có trong mảng")
    else:
        print("="*74)
        while True:
            mutiplier_wanna_trade = float(input("Vui lòng nhập hệ số điểm: "))
            if(mutiplier_wanna_trade < 1.0 or mutiplier_wanna_trade >3.0 ):
                print("Hệ số điểm chỉ được thuộc từ [1.0 - 3.0] !")
                continue 
            break 
        records[result_index]["multiplier"] = mutiplier_wanna_trade
        print()
        print(f">> Đã kích hoạt hệ số x{mutiplier_wanna_trade} cho học viên '{records[result_index]["name"] }' !")
'''HÀM TÍNH ĐIỂM'''
def grade_assignment(records):
    while True:
        id_wanna_to_end = input("Vui lòng nhập mã học viên nhận hệ số: ").strip().upper()
        if(not id_wanna_to_end):
            print("Mã sinh viên không được để trống !")
            continue 
        break 
    result_index = find_index(id_wanna_to_end, records)
    if(result_index == -1):
        print("Mã sinh viên không có trong mảng")
    else:
        print("="*74)
        while True:
            point_wanna_end = int(input("Vui lòng nhập điểm gốc đạt được: "))
            if(point_wanna_end < 0 or point_wanna_end > 100 ):
                print("Hệ số điểm chỉ được thuộc từ [0 - 100] !")
                continue 
            break 
        up_point = int(point_wanna_end * records[result_index]["multiplier"])
        records[result_index]["current_points"] += up_point
        print()
        print(
            f">> Hệ số hiện tại của '{records[result_index]["name"]}' là x{records[result_index]["multiplier"]}. Điểm thực nhận: {up_point} \n"
            f">> Đã cộng {up_point} vào tài khoản\n"
            )
        print()
'''
    HÀM QUẢN LÝ MENU - SWITCH - CASE 
'''

def management_menu():
    while True:
        try:
            choose = show_menu()
        except:
            print()
            print("Lỗi ! lựa chọn không phù hợp")
            print()
            continue 
        match choose:
            case 1:
                print()
                show_student_score(*student_records)
                print()
            case 2:
                print()
                redeem_rewards(student_records)
                print()
            case 3:
                print()
                appeal_score(student_records)
                print()
            case 4:
                print()
                activate_multiplier(student_records)
                print()
            case 5:
                print()
                grade_assignment(student_records)
                print()
            case 6:
                print()
                print("Cảm ơn vì đã sử dụng chương trình")
                print()
                break
            case _:
                print()
                print("Lựa chọn chỉ được từ 1 - 6 !")
                print()
                      

'''
    HÀM CHẠY CHÍNH
'''
     
def main():
    management_menu()
    
if __name__ == "__main__":
    main()        