football_player = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 0,
        "danh_hieu": ""    
    }
]

def point(ct):
    return ct["diem_thanh_tich"]

def win(ct):
    return ct["ban_thang"]

while True:
    decision = int(input("============  Menu   ===========\n"
                         "1. Hiển thị danh sách cầu thủ	\n"
                         "2. Thêm mới cầu thủ		\n"
                         "3. Cập nhật thông tin cầu thủ\n"
                         "4. Xoá cầu thủ\n"
                         "5. Tìm kiếm cầu thủ\n"
                         "6. Sắp xếp danh sách cầu thủ\n"
                         "7. Thống kê cầu thủ theo danh hiệu\n"
                         "8. Thống kê số lượng cầu thủ theo danh hiệu.	\n"
                         "9. Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất\n"
                         "10. Thoát\n"
                         "Lựa chọn(1-10): "
                         ))
    match decision:
        case 1:
            print("==========    Danh sách cầu thủ   ===========\n"
                  "STT   | Mã cầu thủ  | Tên cầu thủ   | Số trận  | Bàn thắng | Kiến tạo | Điểm thành tích | Danh hiệu\n"
                 )
            for i in football_player:
                print(f"{football_player.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |   {i["so_tran"]}    |     {i["ban_thang"]}     |   {i["kien_tao"]}   |     {i["diem_thanh_tich"]}     |  {i["danh_hieu"]}    ")
        case 2:
            while True:
                found = False
                new_id = input("Nhập vào mã cầu thủ mới: ").strip().upper()
                for i in football_player:
                    if new_id == i["ma_ct"]:
                        found = True
                        print("Mã cầu thủ này đã tồn tại")
                        break
                if not found:
                    break
                
            new_name = input("Nhập vào tên cầu thủ mới: ").strip().title()
            while True:
                new_attend = int(input("Nhập vào số trận: "))
                if new_attend < 0:
                    print("Số trận tham gia không được âm")
                else:
                    break
            while True:
                new_win = int(input("Nhập vào số bàn thắng: "))
                if new_win < 0:
                    print("Số bàn thắng không được âm")
                else:
                    break
            while True:
                new_assist = int(input("Nhập vào số lần kiến tạo: "))
                if new_assist < 0:
                    print("Số lần kiến tạo không được âm")
                else:
                    break
            player_point = (new_win*2)+new_assist
            if player_point > 40:
                title = "Vàng"
            elif player_point > 20:
                title = "Bạc"
            else:
                title = "Đồng"
            football_player.append({
                "ma_ct": new_id,
                "ten_ct": new_name,
                "so_tran": new_attend,
                "ban_thang": new_win,
                "kien_tao": new_assist,
                "diem_thanh_tich": player_point,
                "danh_hieu": title  
            })
            print("Đã thêm thành công cầu thủ mới")
        case 3:
            while True:
                found = False
                new_id = input("Nhập vào mã cầu thủ cập nhật: ").strip().upper()
                for i in football_player:
                    if new_id == i["ma_ct"]:
                        found = True
                        while True:
                            new_win = int(input("Nhập vào số bàn thắng: "))
                            if new_win < 0:
                                print("Số bàn thắng không được âm")
                            else:
                                i["ban_thang"] = new_win
                                break
                        while True:
                            new_assist = int(input("Nhập vào số lần kiến tạo: "))
                            if new_assist < 0:
                                print("Số lần kiến tạo không được âm")
                            else:
                                i["kien_tao"] = new_assist
                                break
                        player_point = (new_win*2)+new_assist
                        i["diem_thanh_tich"] = player_point
                        if player_point > 40:
                            title = "Vàng"
                            i["danh_hieu"] = title
                        elif player_point > 20:
                            title = "Bạc"
                            i["danh_hieu"] = title
                        else:
                            title = "Đồng"
                            i["danh_hieu"] = title
                        print("Đã sửa thành công thông tin cầu thủ ")
                if not found:
                    print("Mã cầu thủ này không tồn tại")
                else:
                    break
        case 4:
            while True:
                found = False
                del_id = input("Nhập vào mã cầu thủ muốn xóa: ").strip().upper()
                for i in football_player:
                    if del_id == i["ma_ct"]:
                        found = True
                        while True:
                            confirm = input("Bạn có chắc muốn xóa? (y/n)").strip().lower()
                            if confirm == "y":
                                football_player.pop(football_player.index(i))
                                print("Đã xóa thành công")
                                break
                            elif confirm == "n":
                                print("Đã hủy xóa")
                                break
                            else:
                                print("Chỉ chọn y hoặc n")
                if not found:
                    print("Mã cầu thủ không tồn tại")
                else: 
                    break
        case 5:
            while True:
                choice = int(input("===== Tìm kiếm cầu thủ =====\n"
                                   "1. Tìm theo tên cầu thủ\n"
                                   "2. Tìm theo mã cầu thủ\n"
                                   "3. Về menu chính\n"
                                   "Lựa chọn(1-2): "
                                   ))
                match choice:
                    case 1:
                        while True:
                            found =False
                            find_name = input("Nhập vào tên cầu thủ cần tìm: ").strip().title()
                            for i in football_player:
                                if find_name in i["ten_ct"]:
                                    found = True
                                    print("STT   | Mã cầu thủ  | Tên cầu thủ   | Số trận  | Bàn thắng | Kiến tạo | Điểm thành tích | Danh hiệu\n")
                                    print(f"{football_player.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |   {i["so_tran"]}    |     {i["ban_thang"]}     |   {i["kien_tao"]}   |     {i["diem_thanh_tich"]}     |  {i["danh_hieu"]}    ")
                            if not found:
                                print("Tên cầu thủ không tồn tại")
                            else:
                                break
                    case 2:
                        while True:
                            found =False
                            find_id = input("Nhập vào mã cầu thủ cần tìm: ").strip().upper()
                            for i in football_player:
                                if find_id == i["ma_ct"]:
                                    found =True
                                    print("STT   | Mã cầu thủ  | Tên cầu thủ   | Số trận  | Bàn thắng | Kiến tạo | Điểm thành tích | Danh hiệu\n")
                                    print(f"{football_player.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |   {i["so_tran"]}    |     {i["ban_thang"]}     |   {i["kien_tao"]}   |     {i["diem_thanh_tich"]}     |  {i["danh_hieu"]}    ")
                            if not found:
                                print("Mã cầu thủ này không tồn tại")
                            else:
                                break
                    case 3:
                        print("Về menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ, chỉ chọn 1-2")
        case 6:
            while True:
                choice = int(input("===== Sắp xếp =====\n"
                                   "1. Điểm thành tích giảm dần\n"
                                   "2. Bàn thắng giảm dần\n"
                                   "3. Về menu chính\n"
                                   "Lựa chọn(1-2): "
                                   ))
                match choice:
                    case 1:
                        rev_point_arrange = sorted(football_player,key = point, reverse = True)
                        print("==========    Danh sách cầu thủ   ===========\n"
                        "STT   | Mã cầu thủ  | Tên cầu thủ   | Số trận  | Bàn thắng | Kiến tạo | Điểm thành tích | Danh hiệu\n"
                        )
                        for i in rev_point_arrange:
                            print(f"{rev_point_arrange.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |   {i["so_tran"]}    |     {i["ban_thang"]}     |   {i["kien_tao"]}   |     {i["diem_thanh_tich"]}     |  {i["danh_hieu"]}    ")
                    case 2:
                        rev_win_arrange = sorted(football_player,key = win, reverse=True)
                        print("==========    Danh sách cầu thủ   ===========\n"
                        "STT   | Mã cầu thủ  | Tên cầu thủ   | Số trận  | Bàn thắng | Kiến tạo | Điểm thành tích | Danh hiệu\n"
                        )
                        for i in rev_win_arrange:
                            print(f"{rev_win_arrange.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |   {i["so_tran"]}    |     {i["ban_thang"]}     |   {i["kien_tao"]}   |     {i["diem_thanh_tich"]}     |  {i["danh_hieu"]}    ")
                    case 3:
                        print("Về menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ, chỉ chọn 1-2")
        case 7:
            count_gold = 0
            count_silver = 0
            count_bronze = 0
            for i in football_player:
                if i["danh_hieu"] == "Vàng":
                    count_gold+=1
                elif i["danh_hieu"]=="Bạc":
                    count_silver+=1
                elif i["danh_hieu"]== "Đồng":
                    count_bronze+=1
            print(f"Số lượng cầu thủ đạt danh hiệu vàng: {count_gold}\n"
                  f"Số lượng cầu thủ đạt danh hiệu bạc: {count_silver}\n"
                  f"Số lượng cầu thủ đạt danh hiệu đồng: {count_bronze}\n"
                  f"Tổng số cầu thủ: {len(football_player)}"
                  )
        case 8:
            count_gold = 0
            count_silver = 0
            count_bronze = 0
            for i in football_player:
                if i["danh_hieu"] == "Vàng":
                    count_gold+=1
                elif i["danh_hieu"]=="Bạc":
                    count_silver+=1
                elif i["danh_hieu"]== "Đồng":
                    count_bronze+=1
            print(f"Số lượng cầu thủ đạt danh hiệu vàng: {count_gold}\n"
                  f"Số lượng cầu thủ đạt danh hiệu bạc: {count_silver}\n"
                  f"Số lượng cầu thủ đạt danh hiệu đồng: {count_bronze}\n"
                  f"Tổng số cầu thủ: {len(football_player)}"
                  )
        case 9:
            max = -9**10
            min = 9**10
            for i in football_player:
                if i["diem_thanh_tich"] < min:
                    min = i["diem_thanh_tich"]
                    min_value = football_player.index(i)
                if i["diem_thanh_tich"] >max:
                    max = i["diem_thanh_tich"]
                    max_value = football_player.index(i)
            for i in football_player:
                if max_value == football_player.index(i):
                    print("Cầu thủ có nhiều điểm thành tích nhất: ")
                    print(f"{football_player.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |     {i["diem_thanh_tich"]}     ")
                elif min_value == football_player.index(i):
                    print("Cầu thủ có ít điểm thành tích nhất: ")
                    print(f"{football_player.index(i)+1}     | {i["ma_ct"]}         | {i["ten_ct"]}        |     {i["diem_thanh_tich"]}     ")
        case 10:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, chỉ chọn từ 1- 10")